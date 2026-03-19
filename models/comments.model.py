from pydantic import BaseModel
from typing import List, Optional



class Comment(BaseModel):
    id: int
    content: str
    replies: Optional[List[List['Comment']]] = None  # Recursive field for nested comments
    

Comment.model_rebuild()

comment_data = Comment(
    id=1,
    content="This is a comment.",
    replies=[
        [
            Comment(
                id=2,
                content="This is a reply to the comment.",
                replies=[
                    [
                        Comment(
                            id=3,
                            content="This is a nested reply.",
                            replies=None
                        )
                    ]
                ]
            )
        ]
    ]
)