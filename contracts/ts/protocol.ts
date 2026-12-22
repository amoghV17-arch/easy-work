export interface Error {
  code: string;
  message: string;
}

export interface CameraInfo {
  name: string;
  instance_id: string;
  device_class: string;
}

export interface LatencySummary {
  tracking_ms: number;
  pointer_ms: number;
  software_ms: number;
}

export interface RecognitionDiagnostics {
  enabled: boolean;
  actions: number;
  error: string | null;
}

export interface Request {
  v: 1;
  type: "req";
  id: string;
  method: string;
  params?: Record<string, unknown>;
}

export interface Response {
  v?: 1;
  type?: "res";
  id: string;
  ok: boolean;
  result?: Record<string, unknown> | null;
  error?: Error | null;
}

export interface Event {
  v?: 1;
  type?: "evt";
  event: string;
  data: Record<string, unknown>;
}

export interface EmptyParams {

}

export interface HelloResult {
  protocol: 1;
  version: string;
  capabilities: Array<string>;
}

export interface GestureModeResult {
  running: boolean;
}

export interface PreviewResult {
  subscribed: boolean;
}

export interface PreviewFrameData {
  seq: number;
  jpeg_base64: string;
}

export interface CameraListResult {
  devices: Array<CameraInfo>;
  note: string;
}

export interface DiagnosticsResult {
  running: boolean;
  error: string | null;
  processed_frames: number;
  callback_latency_p95: LatencySummary | null;
  last_timestamps_ns: [number, number, number] | null;
  recognition?: RecognitionDiagnostics | null;
}
