class Memory:
    def __init__(self):
        self.data = {}

    def store(self, key, value):
        if key not in self.data:
            self.data[key] = []
        self.data[key].append(value)

    def retrieve(self, key):
        if key in self.data:
            return self.data[key][-1]
        return None

    def clear(self):
        self.data = {}


class Tool:
    def __init__(self, name):
        self.name = name

    def execute(self, *args):
        pass


class SearchTool(Tool):
    def __init__(self):
        super().__init__("SearchTool")
        self.corpus = [
            "Python is used for AI.",
            "Activate venv using env\\Scripts\\activate.",
            "Virtual environments isolate dependencies.",
            "Summaries make long text short."
        ]

    def execute(self, query):
        results = []
        for line in self.corpus:
            if query.lower() in line.lower():
                results.append(line)
        return results


class SummaryTool(Tool):
    def __init__(self):
        super().__init__("SummaryTool")

    def execute(self, text):
        sentences = text.split(".")
        if sentences:
            return sentences[0].strip() + "."
        return ""


class Agent:
    def __init__(self, name, role, memory, tools):
        self.name = name
        self.role = role
        self.memory = memory
        self.tools = tools

    def run(self):
        print("\nAgent Running:", self.name)
        plan = self.think()
        print("Plan:", plan)
        self.act(plan)

    def think(self):
        goal = self.memory.retrieve("goal")
        if goal:
            return [
                {"action": "search", "query": goal},
                {"action": "summarize"}
            ]
        return [{"action": "idle"}]

    def act(self, plan):
        for step in plan:
            action = step["action"]

            if action == "search":
                tool = self.tools["search"]
                query = step["query"]
                results = tool.execute(query)
                self.memory.store("last_search", results)
                print("\nSearch Results:", results)

            elif action == "summarize":
                tool = self.tools["summary"]
                results = self.memory.retrieve("last_search")
                if results:
                    text = " ".join(results)
                    summary = tool.execute(text)
                    self.memory.store("last_summary", summary)
                    print("Summary:", summary)

            elif action == "idle":
                print("No goal found. Agent is idle.")


memory = Memory()
memory.store("goal", "activate")

search = SearchTool()
summary = SummaryTool()

tools = {
    "search": search,
    "summary": summary
}

agent = Agent("Luna", "Helper", memory, tools)
agent.run()

print("\nMemory Snapshot:")
print("Goal:", memory.retrieve("goal"))
print("Last Search:", memory.retrieve("last_search"))
print("Last Summary:", memory.retrieve("last_summary"))
