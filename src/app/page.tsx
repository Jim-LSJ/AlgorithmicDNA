import React from 'react';
import { getLibraryDashboardData } from '@/lib/library';
import HomeClient from '@/components/HomeClient';

export default function Home() {
  const data = getLibraryDashboardData();

  return (
    <HomeClient
      patterns={data.patterns}
      searchableProblems={data.searchableProblems}
      totalCanonicalPatterns={data.totalCanonicalPatterns}
      totalVariants={data.totalVariants}
      totalUniqueProblems={data.totalUniqueProblems}
    />
  );
}
