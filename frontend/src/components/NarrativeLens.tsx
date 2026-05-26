'use client';

import React from 'react';
import { Card, CardHeader, CardTitle, CardContent } from '@/lib/card';

interface NarrativeLensProps {
  summary: string;
  narrative?: string;
  riskNarrative?: string;
  criticalMilestone: string;
  lens: 'business' | 'technical';
}

export const NarrativeLens: React.FC<NarrativeLensProps> = ({
  summary,
  narrative,
  riskNarrative,
  criticalMilestone,
  lens,
}) => {
  return (
    <Card>
      <CardHeader>
        <CardTitle className="capitalize">{lens} View Summary</CardTitle>
      </CardHeader>
      <CardContent className="space-y-4">
        <div>
          <h4 className="font-semibold text-gray-900 mb-2">Status Summary</h4>
          <p className="text-sm text-gray-700 leading-relaxed">{summary}</p>
        </div>

        <div className="p-3 bg-blue-50 rounded-lg border border-blue-200">
          <p className="text-xs font-semibold text-blue-900 uppercase">
            Next Critical {lens === 'business' ? 'Milestone' : 'Step'}
          </p>
          <p className="text-sm text-blue-800 mt-1">{criticalMilestone}</p>
        </div>

        {narrative && (
          <div>
            <h4 className="font-semibold text-gray-900 mb-2">
              {lens === 'business' ? 'Impact' : 'Technical'} Narrative
            </h4>
            <p className="text-sm text-gray-700 leading-relaxed">{narrative}</p>
          </div>
        )}

        {riskNarrative && (
          <div className="p-3 bg-amber-50 rounded-lg border border-amber-200">
            <h4 className="font-semibold text-amber-900 mb-1">Risks</h4>
            <p className="text-sm text-amber-800">{riskNarrative}</p>
          </div>
        )}
      </CardContent>
    </Card>
  );
};
