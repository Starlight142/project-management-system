export interface HealthStatus {
  status: string
  service: string
  environment: string
  database_driver: string
}

export interface ApiError {
  detail: string
  code: string
}

export type HealthProbeResult =
  | { ok: true; data: HealthStatus }
  | { ok: false; error: ApiError }

export type Dev1ModuleKey =
  | 'auth'
  | 'workspace'
  | 'members'
  | 'permissions'
  | 'invitations'
  | 'subscription'

export interface Dev1ModuleMetadata {
  key: Dev1ModuleKey
  label: string
  owner: 'Developer 1 (Platform & SaaS)'
  status: 'placeholder'
  summary: string
  route: string
}
