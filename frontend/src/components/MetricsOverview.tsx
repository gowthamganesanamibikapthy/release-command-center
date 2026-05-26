'use client';

import React from 'react';
import { Card, CardHeader, CardTitle, CardContent } from '@/lib/card';

interface MetricsOverviewProps {
  deploymentProgress: number;
  changeFailureRate: number;
  maxDowntimeMinutes: number;
}

export const MetricsOverview: React.FC<MetricsOverviewProps> = ({
  deploymentProgress,
  changeFailureRate,
  maxDowntimeMinutes,
}) => {
  return (
    <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
      <Card>
        <CardContent className="pt-6">
          <div className="text-center">
            <p className="text-4xl font-bold text-blue-600">
              {Math.round(deploymentProgress)}%
            </p>
            <p className="text-sm text-gray-600 mt-2">Deployment Progress</p>
          </div>
        </CardContent>
      </Card>

      <Card>
        <CardContent className="pt-6">
          <div className="text-center">
            <p className="text-4xl font-bold text-green-600">
              {(changeFailureRate * 100).toFixed(1)}%
            </p>
            <p className="text-sm text-gray-600 mt-2">Change Failure Risk</p>
          </div>
        </CardContent>
      </Card>

      <Card>
        <CardContent className="pt-6">
          <div className="text-center">
            <p className="text-4xl font-bold text-amber-600">
              {maxDowntimeMinutes}m
            </p>
            <p className="text-sm text-gray-600 mt-2">Max Acceptable Downtime</p>
          </div>
        </CardContent>
      </Card>
    </div>
  );
};
