'use client';

import React from 'react';
import { Card, CardHeader, CardTitle, CardContent } from '@/lib/card';
import { Progress } from '@/lib/progress';
import { Badge } from '@/lib/badge';

interface ReadinessChecklistProps {
  items: Array<{
    item_id: string;
    title: string;
    description: string;
    status: 'PASSED' | 'PENDING' | 'IN_PROGRESS' | 'FAILED';
    assigned_to?: string;
  }>;
}

const statusColors = {
  PASSED: 'bg-green-100 text-green-800',
  PENDING: 'bg-gray-100 text-gray-800',
  IN_PROGRESS: 'bg-blue-100 text-blue-800',
  FAILED: 'bg-red-100 text-red-800',
};

export const ReadinessChecklist: React.FC<ReadinessChecklistProps> = ({
  items,
}) => {
  const passedCount = items.filter((i) => i.status === 'PASSED').length;
  const readinessPercentage = (passedCount / items.length) * 100;

  return (
    <Card>
      <CardHeader>
        <div className="flex items-center justify-between">
          <CardTitle>Go/No-Go Gate Readiness</CardTitle>
          <Badge variant="green">{passedCount} / {items.length}</Badge>
        </div>
      </CardHeader>
      <CardContent className="space-y-4">
        <Progress value={readinessPercentage} showLabel={true} />
        <div className="space-y-2">
          {items.map((item) => (
            <div
              key={item.item_id}
              className="flex items-start justify-between p-3 bg-gray-50 rounded-lg"
            >
              <div className="flex-1">
                <p className="font-medium text-sm text-gray-900">{item.title}</p>
                <p className="text-xs text-gray-600 mt-1">{item.description}</p>
                {item.assigned_to && (
                  <p className="text-xs text-gray-500 mt-1">
                    Assigned to: {item.assigned_to}
                  </p>
                )}
              </div>
              <span
                className={`px-2 py-1 rounded text-xs font-medium ${
                  statusColors[item.status]
                }`}
              >
                {item.status}
              </span>
            </div>
          ))}
        </div>
      </CardContent>
    </Card>
  );
};
