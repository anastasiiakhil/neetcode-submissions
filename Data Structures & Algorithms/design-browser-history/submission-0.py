class UrlNode:
    def __init__(self, url: str):
        self.prev = None
        self.url = url
        self.next = None

class BrowserHistory:

    def __init__(self, homepage: str):
        self.node = UrlNode(homepage)
        
    def visit(self, url: str) -> None:
        node = UrlNode(url)
        node.prev = self.node
        self.node.next = node
        self.node = node

    def back(self, steps: int) -> str:
        while steps > 0 and self.node.prev is not None:
            self.node = self.node.prev
            steps -= 1
        return self.node.url

    def forward(self, steps: int) -> str:
        while steps > 0 and self.node.next is not None:
            self.node = self.node.next
            steps -= 1
        return self.node.url


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)