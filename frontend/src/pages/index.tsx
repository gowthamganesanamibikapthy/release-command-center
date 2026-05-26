'use client';

import React, { useState, useEffect } from 'react';
import { AudienceLensToggle } from '@/components/AudienceLensToggle';
import { StatusBlock } from '@/components/StatusBlock';
import { MetricsOverview } from '@/components/MetricsOverview';
import { ReadinessChecklist } from '@/components/ReadinessChecklist';
import { MilestoneTimeline } from '@/components/MilestoneTimeline';
import { OKRSummary } from '@/components/OKRSummary';
import { NarrativeLens } from '@/components/NarrativeLens';
import { Card, CardHeader, CardTitle, CardContent } from '@/lib/card';
import { deploymentApi, DeploymentPlan } from '@/lib/api';

type Audience = 'business' | 'technical';

export default function Dashboard() {
  const [audience, setAudience] = useState<Audience>('business');
  const [deployment, setDeployment] = useState<DeploymentPlan | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const loadDeployment = async () => {
      try {
        setLoading(true);
        setError(null);

        // Try to fetch existing deployments, or generate a new one
        const deployments = await deploymentApi.listDeployments();

        if (deployments.length > 0) {
          setDeployment(deployments[0]);
        } else {
          // Generate a sample deployment for demo
          const newDeployment = await deploymentApi.generateDeployment({
            deployment_context: 'Enterprise ERP Cloud Rollout with Zero-Downtime Migration',
            strategy: 'industry-standard',
            system_name: 'Enterprise ERP Cloud Rollout',
            estimated_go_live: new Date(Date.now() + 3 * 24 * 60 * 60 * 1000).toISOString(),
            owner_email: 'release-manager@company.com',
          });
          setDeployment(newDeployment);
        }
      } catch (err) {
        setError(
          err instanceof Error ? err.message : 'Failed to load deployment'
        );
        console.error('Error loading deployment:', err);
      } finally {
        setLoading(false);
      }
    };

    loadDeployment();
  }, []);

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <Card>
          <CardContent className="pt-6">
            <div className="text-center">
              <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto mb-4"></div>
              <p className="text-gray-600">Loading deployment dashboard...</p>
            </div>
          </CardContent>
        </Card>
      </div>
    );
  }

  if (error || !deployment) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center p-4">
        <Card>
          <CardContent className="pt-6">
            <div className="text-center text-red-600">
              <p className="font-semibold mb-2">Error Loading Dashboard</p>
              <p className="text-sm">
                {error || 'No deployment data available'}
              </p>
              <p className="text-xs text-gray-500 mt-4">
                Make sure the backend API is running at{' '}
                {process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'}
              </p>
            </div>
          </CardContent>
        </Card>
      </div>
    );
  }

  const businessLens = deployment.lens_data.business;
  const technicalLens = deployment.lens_data.technical;

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <div className="bg-white border-b border-gray-200 sticky top-0 z-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
          <div className="flex items-center justify-between">
            <div>
              <h1 className="text-2xl font-bold text-gray-900">
                Release Command Center
              </h1>
              <p className="text-sm text-gray-600 mt-1">
                {deployment.system_name}
              </p>
            </div>
            <div className="text-right">
              <p className="text-sm font-medium text-gray-600">
                Release ID: {deployment.release_id}
              </p>
              <p className="text-xs text-gray-500">
                Last Updated:{' '}
                {new Date(deployment.updated_at).toLocaleString()}
              </p>
            </div>
          </div>
        </div>
      </div>

      {/* Main Content */}
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Audience Lens Toggle */}
        <div className="mb-8">
          <AudienceLensToggle audience={audience} onChange={setAudience} />
        </div>

        {/* Status Block */}
        <div className="mb-8">
          <StatusBlock
            status={deployment.current_status}
            title={
              audience === 'business'
                ? 'Deployment Status'
                : 'Technical Status'
            }
            description={
              audience === 'business'
                ? businessLens.summary
                : technicalLens.summary
            }
            details={
              audience === 'business'
                ? `Next milestone: ${businessLens.critical_milestone}`
                : `Next critical step: ${technicalLens.critical_milestone}`
            }
          />
        </div>

        {/* Metrics Overview */}
        <div className="mb-8">
          <MetricsOverview
            deploymentProgress={
              deployment.milestones.length > 0
                ? deployment.milestones.reduce(
                    (sum, m) => sum + m.completion_percentage,
                    0
                  ) / deployment.milestones.length
                : 0
            }
            changeFailureRate={deployment.change_failure_rate}
            maxDowntimeMinutes={deployment.max_acceptable_downtime_minutes}
          />
        </div>

        {/* Main Content Grid */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {/* Left Column: Business/Technical View */}
          <div className="lg:col-span-2 space-y-8">
            {/* Narrative Lens */}
            <NarrativeLens
              summary={
                audience === 'business'
                  ? businessLens.summary
                  : technicalLens.summary
              }
              narrative={
                audience === 'business'
                  ? businessLens.impact_narrative
                  : undefined
              }
              riskNarrative={
                audience === 'business'
                  ? businessLens.risk_narrative
                  : undefined
              }
              criticalMilestone={
                audience === 'business'
                  ? businessLens.critical_milestone
                  : technicalLens.critical_milestone
              }
              lens={audience}
            />

            {/* Milestones Timeline */}
            <MilestoneTimeline
              milestones={deployment.milestones}
              lens={audience}
            />
          </div>

          {/* Right Column: Checklists & OKRs */}
          <div className="space-y-8">
            {/* Readiness Checklist */}
            <ReadinessChecklist items={deployment.readiness_checklists} />

            {/* OKRs */}
            {audience === 'business' && (
              <div>
                <h3 className="text-lg font-semibold text-gray-900 mb-4">
                  Deployment OKRs
                </h3>
                <OKRSummary okrs={deployment.okrs} />
              </div>
            )}

            {/* Technical Diagnostics (shown only in technical view) */}
            {audience === 'technical' && technicalLens.diagnostics && (
              <Card>
                <CardHeader>
                  <CardTitle>System Diagnostics</CardTitle>
                </CardHeader>
                <CardContent>
                  <div className="space-y-3">
                    {Object.entries(technicalLens.diagnostics).map(
                      ([key, value]) => (
                        <div
                          key={key}
                          className="flex items-center justify-between p-2 bg-gray-50 rounded"
                        >
                          <span className="text-sm text-gray-600">
                            {key.replace(/_/g, ' ')}
                          </span>
                          <span className="text-sm font-medium text-gray-900">
                            {String(value)}
                          </span>
                        </div>
                      )
                    )}
                  </div>
                </CardContent>
              </Card>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
