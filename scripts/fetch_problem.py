#!/usr/bin/env python3
"""Fetch LeetCode problem metadata & statement via GraphQL, filter Algorithms & non-paid,
and enrich with zerotrac ratings from data/leetcode_ratings.json."""

import argparse
import html
import json
import re
import sys
import urllib.request
from pathlib import Path
from typing import Any, Dict, List, Optional

ROOT = Path(__file__).resolve().parent.parent
RATINGS_PATH = ROOT / "data" / "leetcode_ratings.json"
PROGRESS_PATH = ROOT / "progress.json"
GRAPHQL_URL = "https://leetcode.com/graphql"

LIST_QUERY = """
query problemsetQuestionList($categorySlug: String, $limit: Int, $skip: Int, $filters: QuestionListFilterInput) {
  problemsetQuestionList: questionList(
    categorySlug: $categorySlug
    limit: $limit
    skip: $skip
    filters: $filters
  ) {
    total: totalNum
    questions: data {
      frontendQuestionId: questionFrontendId
      title
      titleSlug
      difficulty
      isPaidOnly
      topicTags {
        name
        slug
      }
    }
  }
}
"""

DETAIL_QUERY = """
query questionData($titleSlug: String!) {
  question(titleSlug: $titleSlug) {
    questionFrontendId
    title
    titleSlug
    categoryTitle
    difficulty
    isPaidOnly
    content
    exampleTestcaseList
    topicTags {
      name
      slug
    }
    codeSnippets {
      langSlug
      code
    }
  }
}
"""


def gql_request(query: str, variables: Dict[str, Any]) -> Dict[str, Any]:
    payload = json.dumps({"query": query, "variables": variables}).encode("utf-8")
    req = urllib.request.Request(
        GRAPHQL_URL,
        data=payload,
        headers={
            "Content-Type": "application/json",
            "User-Agent": "Mozilla/5.0",
            "Referer": "https://leetcode.com/problemset/",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    if "errors" in data:
        raise RuntimeError(f"GraphQL error: {data['errors']}")
    return data["data"]


def load_ratings() -> Dict[int, Dict[str, Any]]:
    if not RATINGS_PATH.exists():
        return {}
    raw = json.loads(RATINGS_PATH.read_text(encoding="utf-8"))
    return {int(item["ID"]): item for item in raw if "ID" in item}


def load_progress() -> Dict[str, Any]:
    if PROGRESS_PATH.exists():
        return json.loads(PROGRESS_PATH.read_text(encoding="utf-8"))
    return {
        "nextProblemId": 1,
        "completed": [],
        "skipped": {},
        "failed": {},
    }


def save_progress(progress: Dict[str, Any]) -> None:
    PROGRESS_PATH.write_text(
        json.dumps(progress, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


def html_to_text(raw_html: Optional[str]) -> str:
    if not raw_html:
        return ""
    text = re.sub(r"<pre[^>]*>", "\n```\n", raw_html)
    text = re.sub(r"</pre>", "\n```\n", text)
    text = re.sub(r"<li[^>]*>", "\n- ", text)
    text = re.sub(r"</?(p|div|br|ul|ol|h[1-6])[^>]*>", "\n", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = html.unescape(text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def lookup_slug_by_id(problem_id: int) -> Optional[Dict[str, Any]]:
    data = gql_request(
        LIST_QUERY,
        {
            "categorySlug": "",
            "limit": 20,
            "skip": 0,
            "filters": {"searchKeywords": str(problem_id)},
        },
    )
    for q in data["problemsetQuestionList"]["questions"]:
        if str(q["frontendQuestionId"]) == str(problem_id):
            return q
    return None


def fetch_problem_detail(problem_id: int, ratings: Dict[int, Dict[str, Any]]) -> Dict[str, Any]:
    rating_info = ratings.get(problem_id, {})
    slug = rating_info.get("TitleSlug")
    if not slug:
        summary = lookup_slug_by_id(problem_id)
        if not summary:
            return {"problemId": problem_id, "status": "not_found"}
        slug = summary["titleSlug"]

    detail = gql_request(DETAIL_QUERY, {"titleSlug": slug})["question"]
    if not detail:
        return {"problemId": problem_id, "status": "not_found"}

    category = detail.get("categoryTitle", "")
    is_paid = bool(detail.get("isPaidOnly"))
    if category != "Algorithms":
        return {
            "problemId": problem_id,
            "titleSlug": detail["titleSlug"],
            "categoryTitle": category,
            "status": "skipped",
            "reason": f"non_algorithm:{category}",
        }
    if is_paid:
        return {
            "problemId": problem_id,
            "titleSlug": detail["titleSlug"],
            "categoryTitle": category,
            "status": "skipped",
            "reason": "paid_only",
        }

    py_snippet = ""
    for snip in detail.get("codeSnippets") or []:
        if snip.get("langSlug") == "python3":
            py_snippet = snip.get("code", "")
            break

    rating_info = ratings.get(problem_id, {})
    return {
        "problemId": problem_id,
        "status": "ok",
        "title": detail["title"],
        "titleZh": rating_info.get("TitleZH", ""),
        "titleSlug": detail["titleSlug"],
        "difficulty": detail["difficulty"],
        "rating": round(rating_info["Rating"], 1) if "Rating" in rating_info else None,
        "contest": rating_info.get("ContestID_en"),
        "leetcodeUrl": f"https://leetcode.com/problems/{detail['titleSlug']}/",
        "officialTags": [t["name"] for t in (detail.get("topicTags") or [])],
        "python3Snippet": py_snippet,
        "exampleTestcases": detail.get("exampleTestcaseList") or [],
        "statement": html_to_text(detail.get("content")),
    }


def main():
    parser = argparse.ArgumentParser(description="Fetch LeetCode algorithm problems.")
    parser.add_argument("--id", type=int, help="Fetch a specific problem ID")
    parser.add_argument("--next", type=int, help="Fetch next N valid Algorithms problems from progress.json")
    parser.add_argument("--out", type=str, help="Optional output JSON file path")
    parser.add_argument("--update-skipped", action="store_true", help="Record skipped IDs into progress.json")
    args = parser.parse_args()

    ratings = load_ratings()

    if args.id is not None:
        result = fetch_problem_detail(args.id, ratings)
        output = json.dumps(result, ensure_ascii=False, indent=2)
        if args.out:
            Path(args.out).write_text(output + "\n", encoding="utf-8")
        else:
            print(output)
        return

    if args.next is not None:
        progress = load_progress()
        completed = set(progress.get("completed", []))
        skipped = progress.get("skipped", {})
        curr_id = int(progress.get("nextProblemId", 1))
        batch: List[Dict[str, Any]] = []
        scanned = 0

        while len(batch) < args.next and scanned < max(args.next * 25, 50):
            if curr_id in completed or str(curr_id) in skipped:
                curr_id += 1
                continue
            scanned += 1
            res = fetch_problem_detail(curr_id, ratings)
            if res["status"] == "ok":
                batch.append(res)
            elif res["status"] == "skipped":
                skipped[str(curr_id)] = res["reason"]
            elif res["status"] == "not_found":
                skipped[str(curr_id)] = "not_found"
            curr_id += 1

        if args.update_skipped:
            progress["skipped"] = skipped
            save_progress(progress)

        output = json.dumps(batch, ensure_ascii=False, indent=2)
        if args.out:
            Path(args.out).parent.mkdir(parents=True, exist_ok=True)
            Path(args.out).write_text(output + "\n", encoding="utf-8")
            print(f"Fetched {len(batch)} problems -> {args.out}")
        else:
            print(output)
        return

    parser.print_help()
    sys.exit(1)


if __name__ == "__main__":
    main()
