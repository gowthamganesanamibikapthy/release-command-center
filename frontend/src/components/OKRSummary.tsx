'use client';

import React from 'react';
import { Card, CardHeader, CardTitle, CardContent } from '@/lib/card';

interface OKRSummaryProps {
  okrs: Array<{
    objective: string;
    key_results: Record<string, any>;
    aligned_milestones: string[];
  }>;
}

export const OKRSummary: React.FC<OKRSummaryProps> = ({ okrs }) => {
  return (
    <div className="space-y-4">
      {okrs.map((okr, index) => (
        <Card key={index}>
          <CardContent className="pt-6">
            <h3 className="font-semibold text-gray-900 mb-3">
              {okr.objective}
            </h3>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              {Object.entries(okr.key_results).map(([krName, krValue]) => (
                <div key={krName} className="p-3 bg-gray-50 rounded-lg">
                  <p className="text-xs font-medium text-gray-600 uppercase">
                    {krName.replace(/_/g, ' ')}
                  </p>
                  {typeof krValue === 'object' && (
                    <>
                      <p className="text-2xl font-bold text-blue-600 mt-2">
                        {krValue.current || 0}
                      </p>
                      <p className="text-xs text-gray-500 mt-1">
                        Target: {krValue.target || 'N/A'}
                      </p>
                    </>
                  )}
                </div>
              ))}
            </div>
          </CardContent>
        </Card>
      ))}
    </div>
  );
};
