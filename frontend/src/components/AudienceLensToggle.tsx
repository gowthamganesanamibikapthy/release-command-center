'use client';

import React from 'react';
import { Switch } from '@/lib/switch';

interface AudienceLensToggleProps {
  audience: 'business' | 'technical';
  onChange: (audience: 'business' | 'technical') => void;
}

export const AudienceLensToggle: React.FC<AudienceLensToggleProps> = ({
  audience,
  onChange,
}) => {
  const isBusiness = audience === 'business';

  return (
    <div className="flex items-center gap-4 p-4 bg-gradient-to-r from-blue-50 to-indigo-50 rounded-lg border border-blue-200">
      <div className="flex-1">
        <h3 className="text-sm font-semibold text-gray-900">Audience Lens</h3>
        <p className="text-xs text-gray-600 mt-1">
          {isBusiness
            ? 'Business Executive View - High-level milestones and impact'
            : 'Technical Diagnostic View - Deep-dive logs and error diagnostics'}
        </p>
      </div>
      <Switch
        checked={!isBusiness}
        onChange={(checked) => onChange(checked ? 'technical' : 'business')}
        label={isBusiness ? 'Business' : 'Technical'}
      />
    </div>
  );
};
