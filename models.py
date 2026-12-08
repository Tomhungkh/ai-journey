from dataclasses import dataclass, asdict, field

@dataclass
class ActionItem:
    owner: str | None
    task: str
    due: str | None=None

@dataclass
class TokenAnswer:
    action_items: list[ActionItem]

@dataclass
class Classification:
    label: str
    confidence: float

@dataclass
class Note:
    title: str
    summary: str
    action_items: list[ActionItem]
    decisions: list[str] = field(default_factory=list)

if __name__ == "__main__":
    demo = Note(
        title="Standup 27 Nov",
        summary="Team aligned on scope; one blocker on the vector DB.",
        action_items=[
            ActionItem(owner="Tom", task="Finish eval script", due="Friday"),
            ActionItem(owner="Priya", task="Pick a vector DB", due="Tuesday"),
            ActionItem(owner="Tom", task="Skip reranking for now"),
        ],
        decisions=["Skip reranking work until after the demo"],
    )
    print(demo)
    print()
    print(asdict(demo))