import { useCallback, useEffect, useState } from 'react'
import { Link, Navigate, Route, Routes, useParams } from 'react-router-dom'
import { authModule } from '../features/auth'
import { invitationsModule } from '../features/invitations'
import { membersModule } from '../features/members'
import { permissionsModule } from '../features/permissions'
import { subscriptionModule } from '../features/subscription'
import { workspaceModule } from '../features/workspace'
import { API_BASE_URL, fetchHealth } from '../services/api'
import type { Dev1ModuleMetadata, HealthProbeResult } from '../types/common'

const DEV1_MODULES: Dev1ModuleMetadata[] = [
  authModule,
  workspaceModule,
  membersModule,
  permissionsModule,
  invitationsModule,
  subscriptionModule,
]

function FoundationOverviewPage() {
  const [probe, setProbe] = useState<HealthProbeResult | null>(null)
  const [loading, setLoading] = useState(true)

  const runHealthProbe = useCallback(async (signal?: AbortSignal) => {
    setLoading(true)
    const result = await fetchHealth(signal)
    if (!signal?.aborted) {
      setProbe(result)
      setLoading(false)
    }
  }, [])

  useEffect(() => {
    const controller = new AbortController()
    void runHealthProbe(controller.signal)
    return () => controller.abort()
  }, [runHealthProbe])

  return (
    <div className="space-y-6">
      <div className="flex flex-col gap-2 border-b border-slate-200 pb-4 sm:flex-row sm:items-center sm:justify-between">
        <div>
          <h1 className="text-xl font-semibold tracking-tight text-slate-900 sm:text-2xl">
            Foundation Overview
          </h1>
          <p className="mt-1 text-sm text-slate-600">
            Minimal shared infrastructure and Developer 1 (Platform &amp; SaaS) bootstrap shell.
          </p>
        </div>
        <button
          type="button"
          onClick={() => void runHealthProbe()}
          disabled={loading}
          className="inline-flex items-center justify-center rounded-md border border-slate-300 bg-white px-3.5 py-2 text-sm font-medium text-slate-700 shadow-xs hover:bg-slate-50 disabled:cursor-not-allowed disabled:opacity-60"
        >
          {loading ? 'Checking Backend...' : 'Re-check Backend Health'}
        </button>
      </div>

      <section className="rounded-lg border border-slate-200 bg-white p-5 shadow-xs">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <div>
            <h2 className="text-base font-semibold text-slate-900">Backend API Connectivity</h2>
            <p className="mt-0.5 text-xs text-slate-500">
              Probe target: <code className="rounded bg-slate-100 px-1.5 py-0.5">{API_BASE_URL}/health</code>
            </p>
          </div>
          {loading ? (
            <span className="rounded-full bg-slate-100 px-3 py-1 text-xs font-medium text-slate-600">
              Probing
            </span>
          ) : probe?.ok ? (
            <span className="rounded-full bg-emerald-50 px-3 py-1 text-xs font-medium text-emerald-700">
              Online
            </span>
          ) : (
            <span className="rounded-full bg-amber-50 px-3 py-1 text-xs font-medium text-amber-800">
              Offline / Unreachable
            </span>
          )}
        </div>

        <div className="mt-4 rounded-md border border-slate-200 bg-slate-50 p-4 text-sm">
          {loading && <p className="text-slate-600">Probing FastAPI health endpoint...</p>}

          {!loading && probe?.ok && (
            <dl className="grid grid-cols-1 gap-3 sm:grid-cols-2 lg:grid-cols-4">
              <div>
                <dt className="text-xs font-medium text-slate-500 uppercase">Status</dt>
                <dd className="mt-0.5 font-mono text-sm font-medium text-slate-900">
                  {probe.data.status}
                </dd>
              </div>
              <div>
                <dt className="text-xs font-medium text-slate-500 uppercase">Service</dt>
                <dd className="mt-0.5 font-mono text-sm font-medium text-slate-900">
                  {probe.data.service}
                </dd>
              </div>
              <div>
                <dt className="text-xs font-medium text-slate-500 uppercase">Environment</dt>
                <dd className="mt-0.5 font-mono text-sm font-medium text-slate-900">
                  {probe.data.environment}
                </dd>
              </div>
              <div>
                <dt className="text-xs font-medium text-slate-500 uppercase">Database Driver</dt>
                <dd className="mt-0.5 font-mono text-sm font-medium text-slate-900">
                  {probe.data.database_driver}
                </dd>
              </div>
            </dl>
          )}

          {!loading && probe && !probe.ok && (
            <div className="space-y-1">
              <p className="font-medium text-slate-800">
                Code: <code className="rounded bg-slate-200 px-1.5 py-0.5 text-xs">{probe.error.code}</code>
              </p>
              <p className="text-slate-600">{probe.error.detail}</p>
            </div>
          )}
        </div>
      </section>

      <section className="space-y-3">
        <div className="flex items-center justify-between">
          <h2 className="text-base font-semibold text-slate-900">Developer 1 Module Registry</h2>
          <span className="text-xs font-medium text-slate-500">
            {DEV1_MODULES.length} placeholder modules registered
          </span>
        </div>

        <div className="grid grid-cols-1 gap-4 md:grid-cols-2 lg:grid-cols-3">
          {DEV1_MODULES.map((mod) => (
            <Link
              key={mod.key}
              to={mod.route}
              className="group rounded-lg border border-slate-200 bg-white p-4 shadow-xs transition-colors hover:border-blue-300 hover:bg-blue-50/20"
            >
              <div className="flex items-center justify-between gap-2">
                <h3 className="text-sm font-semibold text-slate-900 group-hover:text-blue-700">
                  {mod.label}
                </h3>
                <span className="rounded bg-slate-100 px-2 py-0.5 text-[11px] font-medium text-slate-600 uppercase">
                  {mod.status}
                </span>
              </div>
              <p className="mt-2 text-xs leading-relaxed text-slate-600">{mod.summary}</p>
              <p className="mt-3 text-[11px] font-medium text-slate-400">{mod.owner}</p>
            </Link>
          ))}
        </div>
      </section>
    </div>
  )
}

function Dev1ModulePlaceholderPage() {
  const { module: moduleKey } = useParams<{ module: string }>()
  const mod = DEV1_MODULES.find((item) => item.key === moduleKey)

  if (!mod) {
    return (
      <div className="rounded-lg border border-slate-200 bg-white p-6 shadow-xs">
        <h1 className="text-lg font-semibold text-slate-900">Module Not Found</h1>
        <p className="mt-1 text-sm text-slate-600">
          The requested Developer 1 route does not match a registered bootstrap module.
        </p>
        <Link
          to="/"
          className="mt-4 inline-flex rounded-md bg-blue-600 px-3.5 py-2 text-sm font-medium text-white hover:bg-blue-700"
        >
          Back to Foundation Overview
        </Link>
      </div>
    )
  }

  return (
    <div className="space-y-4">
      <div className="flex flex-wrap items-center justify-between gap-2 border-b border-slate-200 pb-4">
        <div>
          <p className="text-xs font-medium tracking-wider text-blue-700 uppercase">
            {mod.owner}
          </p>
          <h1 className="mt-1 text-xl font-semibold tracking-tight text-slate-900 sm:text-2xl">
            {mod.label}
          </h1>
        </div>
        <span className="rounded-full border border-slate-200 bg-white px-3 py-1 text-xs font-medium text-slate-600 uppercase">
          {mod.status}
        </span>
      </div>

      <div className="rounded-lg border border-slate-200 bg-white p-5 shadow-xs">
        <p className="text-sm text-slate-700">{mod.summary}</p>
        <div className="mt-4 rounded-md border border-dashed border-slate-300 bg-slate-50 p-4 text-xs text-slate-600">
          This route (<code className="font-mono">{mod.route}</code>) is an intentional Phase 0
          bootstrap placeholder. Full business logic, forms, and API bindings are excluded at this
          milestone.
        </div>
        <div className="mt-4">
          <Link
            to="/"
            className="text-sm font-medium text-blue-600 hover:text-blue-700 hover:underline"
          >
            Return to Foundation Overview
          </Link>
        </div>
      </div>
    </div>
  )
}

export function AppRoutes() {
  return (
    <Routes>
      <Route path="/" element={<FoundationOverviewPage />} />
      <Route path="/dev1/:module" element={<Dev1ModulePlaceholderPage />} />
      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  )
}
