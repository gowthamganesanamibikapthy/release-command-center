'use client';

import React from 'react';
import { Card, CardHeader, CardTitle, CardContent, CardDescription } from '@/lib/card';
import { Progress } from '@/lib/progress';

interface Milestone {
  milestone_id: string;
  name: string;
  description: string;
  status: string;
  completion_percentage: number;
  runbook_steps?: Array<{
    step_id: string;
    sequence: number;
    title: string;
    description: string;
    estimated_duration_minutes: number;
  }>;
}

interface MilestoneTimelineProps {
  milestones: Milestone[];
  lens: 'business' | 'technical';
}

export const MilestoneTimeline: React.FC<MilestoneTimelineProps> = ({
  milestones,
  lens,
}) => {
  return (
    <Card>
      <CardHeader>
        <CardTitle>Deployment Milestones</CardTitle>
        <CardDescription>
          {lens === 'business'
            ? 'Key business checkpoints'
            : 'Detailed technical execution steps'}
        </CardDescription>
      </CardHeader>
      <CardContent className="space-y-6">
        {milestones.map((milestone, index) => (
          <div key={milestone.milestone_id} className="relative pb-6">
            {index < milestones.length - 1 && (
              <div className="absolute left-4 top-12 w-0.5 h-16 bg-gray-200" />
            )}
            <div className="flex gap-4">
              <div className="flex-shrink-0">
                <div className="flex items-center justify-center w-8 h-8 rounded-full bg-blue-100 border-2 border-blue-600">
                  <span className="text-sm font-semibold text-blue-600">
                    {index + 1}
                  </span>
                </div>
              </div>
              <div className="flex-1">
                <h4 className="font-semibold text-gray-900">{milestone.name}</h4>
                <p className="text-sm text-gray-600 mt-1">
                  {milestone.description}
                </p>
                <div className="mt-3">
                  <Progress
                    value={milestone.completion_percentage}
                    showLabel={true}
                  />
                </div>

                {lens === 'technical' && milestone.runbook_steps && (
                  <div className="mt-4 pl-4 border-l-2 border-gray-200 space-y-2">
                    {milestone.runbook_steps.map((step) => (
                      <div
                        key={step.step_id}
                        className="text-xs text-gray-600 pb-2"
                      >
                        <p className="font-medium text-gray-700">
                          Step {step.sequence}: {step.title}
                        </p>
                        <p className="mt-1">{step.description}</p>
                        <p className="text-gray-500 mt-1">
                          Est. Duration: {step.estimated_duration_minutes}m
                        </p>
                      </div>
                    ))}
                  </div>
                )}
              </div>
            </div>
          </div>
        ))}
      </CardContent>
    </Card>
  );
};
