'use client';

import React from 'react';
import { Badge } from '@/lib/badge';

interface StatusBlockProps {
  status: 'GREEN' | 'AMBER' | 'RED';
  title: string;
  description: string;
  details?: string;
}

const statusConfig = {
  GREEN: {
    bgColor: 'bg-green-50',
    borderColor: 'border-green-200',
    badgeVariant: 'green' as const,
    textColor: 'text-green-800',
  },
  AMBER: {
    bgColor: 'bg-amber-50',
    borderColor: 'border-amber-200',
    badgeVariant: 'amber' as const,
    textColor: 'text-amber-800',
  },
  RED: {
    bgColor: 'bg-red-50',
    borderColor: 'border-red-200',
    badgeVariant: 'red' as const,
    textColor: 'text-red-800',
  },
};

export const StatusBlock: React.FC<StatusBlockProps> = ({
  status,
  title,
  description,
  details,
}) => {
  const config = statusConfig[status];

  return (
    <div
      className={`p-4 rounded-lg border ${config.bgColor} ${config.borderColor}`}
    >
      <div className="flex items-start justify-between gap-4">
        <div className="flex-1">
          <div className="flex items-center gap-2 mb-1">
            <h3 className="font-semibold text-gray-900">{title}</h3>
            <Badge variant={config.badgeVariant}>{status}</Badge>
          </div>
          <p className={`text-sm ${config.textColor} mb-2`}>{description}</p>
          {details && <p className="text-xs text-gray-600">{details}</p>}
        </div>
      </div>
    </div>
  );
};
