from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class DashboardStore:
    overview_metrics: list[dict[str, str]]
    live_camera_feeds: list[dict[str, str]]
    recent_detections: list[dict[str, str]]
    registration_queue: list[dict[str, str]]
    model_status: dict[str, str]
    active_ids: list[dict[str, str]]
    selected_id: dict[str, str]
    training_runs: list[dict[str, str]]
    lifecycle_steps: list[dict[str, str]]
    dataset_coverage: list[dict[str, str]]
    model_registry: list[dict[str, str]]
    settings_sections: list[dict[str, Any]]
    submission_history: list[dict[str, str]] = field(default_factory=list)
    next_submission_index: int = 1

    def add_registration_submission(
        self,
        *,
        subject_name: str,
        access_level: str,
        group_name: str,
        consent_token: str,
        notes: str,
        capture_filenames: list[str],
    ) -> dict[str, str]:
        submission_id = f"ID-{self.next_submission_index:04d}"
        self.next_submission_index += 1

        record = {
            "id": submission_id,
            "subject_name": subject_name,
            "access_level": access_level,
            "group_name": group_name,
            "consent_token": consent_token,
            "notes": notes,
            "captures": ", ".join(capture_filenames),
            "status": "Accepted",
            "submitted_at": "just now",
        }
        self.submission_history.insert(0, record)
        return record


def create_dashboard_store() -> DashboardStore:
    return DashboardStore(
        overview_metrics=[
            {"label": "Active cameras", "value": "18 / 20", "note": "+1 since 06:00", "tone": "healthy"},
            {"label": "People tracked", "value": "312", "note": "Last 30 min window", "tone": "muted"},
            {"label": "Unassigned IDs", "value": "27", "note": "Needs review", "tone": "warning"},
            {"label": "Alerts", "value": "3", "note": "2 camera drops", "tone": "danger"},
        ],
        live_camera_feeds=[
            {"name": "CAM-12 | Dock North", "details": "FPS 26.4  Latency 82ms", "status": "Stable"},
            {"name": "CAM-07 | East Gate", "details": "FPS 21.9  Latency 110ms", "status": "Jitter"},
            {"name": "CAM-03 | Archive Hall", "details": "FPS 0.0  Latency 4.2s", "status": "Down"},
        ],
        recent_detections=[
            {"id": "ID-8F2C", "camera": "CAM-12", "confidence": "0.91", "tone": "healthy"},
            {"id": "ID-13AA", "camera": "CAM-07", "confidence": "0.88", "tone": "healthy"},
            {"id": "ID-4C19", "camera": "CAM-04", "confidence": "0.69", "tone": "warning"},
            {"id": "ID-77E0", "camera": "CAM-02", "confidence": "0.95", "tone": "healthy"},
        ],
        registration_queue=[
            {"subject": "Operator badge 0482", "status": "2 images left"},
            {"subject": "Visitor access 2219", "status": "4 images left"},
            {"subject": "Contractor 3310", "status": "Awaiting consent"},
        ],
        model_status={
            "name": "DC-2.4.3",
            "precision": "92.4%",
            "recall": "88.1%",
            "last_trained": "3 days",
            "coverage_label": "Training data coverage",
            "coverage_value": "18.4k samples",
            "coverage_percent": "72%",
        },
        active_ids=[
            {"id": "ID-8F2C", "last_seen": "11s ago", "camera": "CAM-12", "matches": "6", "confidence": "0.91", "tone": "healthy"},
            {"id": "ID-13AA", "last_seen": "19s ago", "camera": "CAM-07", "matches": "4", "confidence": "0.88", "tone": "healthy"},
            {"id": "ID-4C19", "last_seen": "2m ago", "camera": "CAM-04", "matches": "3", "confidence": "0.69", "tone": "warning"},
            {"id": "ID-77E0", "last_seen": "4m ago", "camera": "CAM-02", "matches": "8", "confidence": "0.95", "tone": "healthy"},
        ],
        selected_id={
            "id": "ID-8F2C",
            "first_seen": "06:14",
            "last_seen": "06:26",
            "camera_trail": "CAM-12, CAM-07",
            "timeline": [
                {"location": "Dock North", "time": "06:14"},
                {"location": "East Gate", "time": "06:20"},
            ],
        },
        training_runs=[
            {"run": "RUN-2451", "status": "Training", "dataset": "Dock-07", "owner": "Nia L.", "metric": "0.901", "tone": "healthy"},
            {"run": "RUN-2449", "status": "Review", "dataset": "Perimeter-03", "owner": "Ira K.", "metric": "0.873", "tone": "warning"},
            {"run": "RUN-2442", "status": "Approved", "dataset": "Archive-11", "owner": "Team Ops", "metric": "0.924", "tone": "muted"},
        ],
        lifecycle_steps=[
            {"label": "Data ingest", "status": "Complete", "tone": "healthy"},
            {"label": "Training", "status": "In progress", "tone": "warning"},
            {"label": "Validation", "status": "Queued", "tone": "muted"},
            {"label": "Deployment", "status": "Blocked", "tone": "danger"},
        ],
        dataset_coverage=[
            {"label": "Dock North", "value": "6.2k", "width": "68%"},
            {"label": "Perimeter East", "value": "4.8k", "width": "54%"},
            {"label": "Warehouse", "value": "3.1k", "width": "39%"},
        ],
        model_registry=[
            {"version": "DC-2.4.3", "status": "Production"},
            {"version": "DC-2.4.4-rc", "status": "Validation"},
            {"version": "DC-2.3.9", "status": "Archived"},
        ],
        settings_sections=[
            {
                "title": "Detection thresholds",
                "description": "Control match confidence and alerting",
                "fields": [
                    {"label": "Match confidence", "placeholder": "0.82"},
                    {"label": "Alert trigger", "placeholder": "0.65"},
                ],
            },
            {
                "title": "Retention policy",
                "description": "Storage and archival controls",
                "fields": [
                    {"label": "Frame retention days", "placeholder": "45"},
                    {"label": "Archive bucket", "placeholder": "dualcam-archive-west"},
                ],
            },
        ],
        submission_history=[
            {
                "id": "ID-77E0",
                "subject_name": "Operator badge 0482",
                "group_name": "Dock Crew",
                "status": "Accepted",
                "submitted_at": "06:12",
                "captures": "front, left, right, top, low",
            },
            {
                "id": "ID-13AA",
                "subject_name": "Visitor access 2219",
                "group_name": "Guest Services",
                "status": "Review",
                "submitted_at": "05:48",
                "captures": "front, left, right, top, low",
            },
            {
                "id": "ID-4C19",
                "subject_name": "Contractor 3310",
                "group_name": "Facilities",
                "status": "Rejected",
                "submitted_at": "05:21",
                "captures": "front, left, right, top, low",
            },
        ],
    )
