
class JiraConnector:

    def __init__(self):
        self.issues = [
            {
                "id": 1,
                "title": "Login Issue",
                "description": "User unable to login",
                "status": "Open"
            },
            {
                "id": 2,
                "title": "Payment Issue",
                "description": "Payment failed",
                "status": "In Progress"
            }
        ]

    # Get all issues
    def get_issues(self):
        return self.issues

    # Get issue by ID
    def get_issue(self, issue_id):
        for issue in self.issues:
            if issue["id"] == issue_id:
                return issue

        return None

    # Create new issue
    def create_issue(self, title, description):
        issue = {
            "id": max(
                [i["id"] for i in self.issues],
                default=0
            ) + 1,
            "title": title,
            "description": description,
            "status": "Open"
        }

        self.issues.append(issue)

        return issue

    # Update issue status
    def update_status(self, issue_id, status):
        issue = self.get_issue(issue_id)

        if issue:
            issue["status"] = status
            return issue

        return None


if __name__ == "__main__":

    jira = JiraConnector()

    print("ALL JIRA ISSUES")
    print(jira.get_issues())

    print("\nGET ISSUE")
    print(jira.get_issue(1))

    print("\nCREATE ISSUE")
    print(jira.create_issue(
        "Database Connection Error",
        "Unable to connect to PostgreSQL database"
    ))

    print("\nUPDATE ISSUE STATUS")
    print(jira.update_status(1, "Resolved"))





