const BASE = '';

async function request<T>(url: string, options?: RequestInit): Promise<T> {
  const res = await fetch(`${BASE}${url}`, options);
  if (!res.ok) {
    const text = await res.text().catch(() => '');
    throw new Error(`${res.status}: ${text || res.statusText}`);
  }
  return res.json();
}

function authHeaders(h: Record<string, string>): HeadersInit {
  return { 'Content-Type': 'application/json', ...h };
}

// Health
export async function getHealth() {
  return request<{ status: string }>('/health');
}

// Cameras
export async function getCameras(auth: Record<string, string>) {
  return request<{ items: Camera[] }>('/api/cameras/', { headers: authHeaders(auth) });
}

export async function syncCameras(auth: Record<string, string>) {
  return request<{ total: number; inserted: number; updated: number }>('/api/cameras/sync', { method: 'POST', headers: authHeaders(auth) });
}

export async function setupDemo(auth: Record<string, string>) {
  return request<{ message: string }>('/api/cameras/demo-setup', { method: 'POST', headers: authHeaders(auth) });
}

export async function getStreamStatus(auth: Record<string, string>) {
  return request<Record<string, any>>('/api/cameras/stream/status', { headers: authHeaders(auth) });
}

export async function startStream(auth: Record<string, string>, cameraId: string) {
  return request<{ message: string }>(`/api/cameras/${cameraId}/stream/start`, { method: 'POST', headers: authHeaders(auth) });
}

export async function stopStream(auth: Record<string, string>, cameraId: string) {
  return request<{ message: string }>(`/api/cameras/${cameraId}/stream/stop`, { method: 'POST', headers: authHeaders(auth) });
}

export async function getCameraHealth(auth: Record<string, string>, cameraId: string) {
  return request<Record<string, any>>(`/api/cameras/${cameraId}/stream/health`, { headers: authHeaders(auth) });
}

// Events (Phase 6 — no auth)
export async function getEvents(auth: Record<string, string>, params?: Record<string, string>) {
  const qs = params ? '?' + new URLSearchParams(params).toString() : '';
  return request<EventItem[]>(`/api/events${qs}`, { headers: authHeaders(auth) });
}

// Investigation (Phase 7 — requires auth)
export async function searchEvents(auth: Record<string, string>, params: Record<string, string>) {
  const qs = '?' + new URLSearchParams(params).toString();
  return request<PaginatedResponse<EventItem>>(`/api/investigations/events${qs}`, { headers: authHeaders(auth) });
}

export async function getTimeline(auth: Record<string, string>, plate: string) {
  return request<TimelineItem[]>(`/api/investigations/vehicles/${plate}/timeline`, { headers: authHeaders(auth) });
}

// Watchlists
export async function getWatchlists(auth: Record<string, string>) {
  return request<Watchlist[]>('/api/watchlists/', { headers: authHeaders(auth) });
}

export async function createWatchlist(auth: Record<string, string>, data: { name: string; description?: string }) {
  return request<Watchlist>('/api/watchlists/', { method: 'POST', headers: authHeaders(auth), body: JSON.stringify(data) });
}

export async function addWatchlistEntry(auth: Record<string, string>, watchlistId: string, data: { normalized_plate: string; description?: string }) {
  return request<WatchlistEntry>(`/api/watchlists/${watchlistId}/entries`, { method: 'POST', headers: authHeaders(auth), body: JSON.stringify(data) });
}

// Alerts
export async function getAlerts(auth: Record<string, string>, page = 1, size = 50) {
  return request<PaginatedResponse<AlertItem>>(`/api/alerts/?page=${page}&size=${size}`, { headers: authHeaders(auth) });
}

export async function acknowledgeAlert(auth: Record<string, string>, alertId: string) {
  return request<AlertItem>(`/api/alerts/${alertId}/acknowledge`, { method: 'POST', headers: authHeaders(auth) });
}

export async function resolveAlert(auth: Record<string, string>, alertId: string) {
  return request<AlertItem>(`/api/alerts/${alertId}/resolve`, { method: 'POST', headers: authHeaders(auth) });
}

// Types
export interface Camera {
  id: string;
  number?: number;
  name?: string;
  location?: string;
  live?: boolean;
  stream_status?: string;
  codec?: string;
  width?: number;
  height?: number;
  fps?: number;
}

export interface EventItem {
  event_id: string;
  event_type: string;
  camera_id: string;
  stream_session_id?: string;
  track_id?: string;
  timestamp: string;
  source: string;
  payload: Record<string, any>;
  created_at?: string;
}

export interface TimelineItem {
  timestamp: string;
  camera: string;
  location?: string;
  event_type: string;
  plate?: string;
  confidence?: number;
  track_id?: string;
}

export interface Watchlist {
  id: string;
  name: string;
  description?: string;
  status: string;
  created_by: string;
  created_at: string;
  updated_at?: string;
  entries: WatchlistEntry[];
}

export interface WatchlistEntry {
  id: string;
  watchlist_id: string;
  normalized_plate: string;
  description?: string;
  status: string;
  created_at: string;
}

export interface AlertItem {
  id: string;
  rule_id: string;
  event_id: string;
  timestamp: string;
  severity: string;
  status: string;
  message: string;
  plate: string;
  camera: string;
  confidence: number;
  created_at: string;
}

export interface PaginatedResponse<T> {
  items: T[];
  total: number;
  page: number;
  size: number;
}
