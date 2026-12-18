import type { ApiError, HealthProbeResult, HealthStatus } from '../types/common'

export const API_BASE_URL: string =
  import.meta.env.VITE_API_BASE_URL?.trim() || 'http://localhost:8000'

export async function fetchHealth(signal?: AbortSignal): Promise<HealthProbeResult> {
  try {
    const response = await fetch(`${API_BASE_URL.replace(/\/+$/, '')}/health`, {
      method: 'GET',
      headers: { Accept: 'application/json' },
      signal,
    })

    if (!response.ok) {
      let apiError: ApiError = {
        detail: `Backend responded with HTTP ${response.status}`,
        code: 'BACKEND_HTTP_ERROR',
      }
      try {
        const body = (await response.json()) as Partial<ApiError>
        if (typeof body.detail === 'string' && body.detail.length > 0) {
          apiError = {
            detail: body.detail,
            code: typeof body.code === 'string' ? body.code : 'BACKEND_HTTP_ERROR',
          }
        }
      } catch {
        // Keep fallback error if response body is not JSON
      }
      return { ok: false, error: apiError }
    }

    const data = (await response.json()) as HealthStatus
    return { ok: true, data }
  } catch (err) {
    if (err instanceof DOMException && err.name === 'AbortError') {
      return {
        ok: false,
        error: {
          detail: 'Health probe aborted',
          code: 'REQUEST_ABORTED',
        },
      }
    }
    return {
      ok: false,
      error: {
        detail: 'Backend API is unreachable. Start FastAPI on port 8000 to verify live health.',
        code: 'BACKEND_OFFLINE',
      },
    }
  }
}
