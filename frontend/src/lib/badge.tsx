import React from 'react';

interface BadgeProps {
  children: React.ReactNode;
  variant?: 'default' | 'green' | 'amber' | 'red';
  className?: string;
}

const variantStyles = {
  default: 'bg-gray-100 text-gray-800',
  green: 'bg-green-100 text-green-800',
  amber: 'bg-amber-100 text-amber-800',
  red: 'bg-red-100 text-red-800',
};

export const Badge: React.FC<BadgeProps> = ({
  children,
  variant = 'default',
  className = "",
}) => (
  <span
    className={`inline-flex items-center px-3 py-1 rounded-full text-sm font-medium ${variantStyles[variant]} ${className}`}
  >
    {children}
  </span>
);
