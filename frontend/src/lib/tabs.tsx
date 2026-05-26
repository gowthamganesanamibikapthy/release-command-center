import React from 'react';

interface TabsProps {
  items: Array<{ label: string; key: string }>;
  activeTab: string;
  onChange: (key: string) => void;
  className?: string;
}

export const Tabs: React.FC<TabsProps & { children: React.ReactNode }> = ({
  items,
  activeTab,
  onChange,
  className = "",
  children,
}) => (
  <div className={className}>
    <div className="flex gap-2 border-b border-gray-200">
      {items.map((item) => (
        <button
          key={item.key}
          onClick={() => onChange(item.key)}
          className={`px-4 py-2 font-medium text-sm transition-colors ${
            activeTab === item.key
              ? 'text-blue-600 border-b-2 border-blue-600'
              : 'text-gray-600 hover:text-gray-900'
          }`}
        >
          {item.label}
        </button>
      ))}
    </div>
    <div className="mt-4">{children}</div>
  </div>
);
