import { useState, type ReactNode } from 'react'
import { NavLink } from 'react-router-dom'
import { authModule } from '../../features/auth'
import { invitationsModule } from '../../features/invitations'
import { membersModule } from '../../features/members'
import { permissionsModule } from '../../features/permissions'
import { subscriptionModule } from '../../features/subscription'
import { workspaceModule } from '../../features/workspace'
import type { Dev1ModuleMetadata } from '../../types/common'

interface AppShellProps {
  children: ReactNode
}

const DEV1_NAV_MODULES: Dev1ModuleMetadata[] = [
  workspaceModule,
  membersModule,
  permissionsModule,
  invitationsModule,
  subscriptionModule,
  authModule,
]

export function AppShell({ children }: AppShellProps) {
  const [sidebarOpen, setSidebarOpen] = useState(false)

  const navLinkClass = ({ isActive }: { isActive: boolean }) =>
    [
      'flex items-center justify-between rounded-md px-3 py-2 text-sm font-medium transition-colors',
      isActive
        ? 'bg-blue-50 text-blue-700'
        : 'text-slate-700 hover:bg-slate-100 hover:text-slate-900',
    ].join(' ')

  return (
    <div className="min-h-screen bg-slate-50 text-slate-900">
      <header className="sticky top-0 z-30 flex h-14 items-center justify-between border-b border-slate-200 bg-white px-4 lg:px-6">
        <div className="flex items-center gap-3">
          <button
            type="button"
            onClick={() => setSidebarOpen((open) => !open)}
            className="inline-flex h-9 w-9 items-center justify-center rounded-md border border-slate-200 text-slate-600 hover:bg-slate-100 hover:text-slate-900 lg:hidden"
            aria-label="Toggle navigation menu"
            aria-expanded={sidebarOpen}
          >
            <svg
              className="h-5 w-5"
              viewBox="0 0 24 24"
              fill="none"
              stroke="currentColor"
              strokeWidth="2"
              strokeLinecap="round"
              strokeLinejoin="round"
              aria-hidden="true"
            >
              <line x1="3" y1="6" x2="21" y2="6" />
              <line x1="3" y1="12" x2="21" y2="12" />
              <line x1="3" y1="18" x2="21" y2="18" />
            </svg>
          </button>

          <div className="flex items-center gap-2.5">
            <span className="inline-flex h-7 w-7 items-center justify-center rounded bg-blue-600 text-xs font-bold tracking-tight text-white">
              PM
            </span>
            <div className="flex items-baseline gap-2">
              <span className="text-sm font-semibold tracking-tight text-slate-900 sm:text-base">
                AI-Powered Project Management System
              </span>
              <span className="hidden rounded bg-slate-100 px-2 py-0.5 text-xs font-medium text-slate-600 sm:inline-block">
                Foundation Shell
              </span>
            </div>
          </div>
        </div>

        <div className="flex items-center gap-2">
          <span className="hidden rounded-full border border-slate-200 bg-slate-50 px-3 py-1 text-xs font-medium text-slate-700 sm:inline-flex">
            Workspace: Unassigned
          </span>
          <span className="rounded-full bg-blue-50 px-3 py-1 text-xs font-medium text-blue-700">
            Dev 1 Scope
          </span>
        </div>
      </header>

      <div className="mx-auto flex max-w-7xl">
        {sidebarOpen && (
          <div
            className="fixed inset-0 z-20 bg-slate-900/30 lg:hidden"
            onClick={() => setSidebarOpen(false)}
            aria-hidden="true"
          />
        )}

        <aside
          className={[
            'fixed inset-y-0 left-0 z-30 w-64 border-r border-slate-200 bg-white pt-14 transition-transform lg:static lg:z-0 lg:block lg:min-h-[calc(100vh-3.5rem)] lg:translate-x-0 lg:pt-0',
            sidebarOpen ? 'translate-x-0' : '-translate-x-full',
          ].join(' ')}
        >
          <nav className="flex h-full flex-col gap-6 p-4" aria-label="Primary navigation">
            <div>
              <p className="px-3 text-xs font-semibold tracking-wider text-slate-400 uppercase">
                Platform
              </p>
              <ul className="mt-2 space-y-1">
                <li>
                  <NavLink
                    to="/"
                    end
                    onClick={() => setSidebarOpen(false)}
                    className={navLinkClass}
                  >
                    <span>Foundation Overview</span>
                  </NavLink>
                </li>
              </ul>
            </div>

            <div>
              <p className="px-3 text-xs font-semibold tracking-wider text-slate-400 uppercase">
                Developer 1 Modules
              </p>
              <ul className="mt-2 space-y-1">
                {DEV1_NAV_MODULES.map((mod) => (
                  <li key={mod.key}>
                    <NavLink
                      to={mod.route}
                      onClick={() => setSidebarOpen(false)}
                      className={navLinkClass}
                    >
                      <span>{mod.label}</span>
                      <span className="rounded bg-slate-100 px-1.5 py-0.5 text-[10px] font-medium text-slate-500 uppercase">
                        Stub
                      </span>
                    </NavLink>
                  </li>
                ))}
              </ul>
            </div>
          </nav>
        </aside>

        <main className="min-w-0 flex-1 p-4 sm:p-6 lg:p-8">{children}</main>
      </div>
    </div>
  )
}
