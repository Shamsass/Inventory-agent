

# from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel
# from agents.run import RunConfig

# gemini_api_key = "AIzaSyBzR4jiMXRY5t458ave_XhuL8ZNj--dxlg"

# # Reference: https://ai.google.dev/gemini-api/docs/openai
# external_client = AsyncOpenAI(
#     api_key=gemini_api_key,
#     base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
# )

# model = OpenAIChatCompletionsModel(
#     model="gemini-2.0-flash",
#     openai_client=external_client
# )

# config = RunConfig(
#     model=model,
#     model_provider=external_client,
#     tracing_disabled=True
# )

# English_teacher = Agent(
#     name="English_teacher",
#     instructions="You are a helpful assistant that can help me with English grammar and vocabulary.",
# )

# # Correct way to run
# result = Runner.run_sync(
#     English_teacher,
#     "how many tenses in grammar?",
#     run_config=config
# )

# print(result.final_output)

from dataclasses import dataclass

@dataclass
class Item:
    id: int
    name: str
    quantity: int

class InventoryAgent:
    def __init__(self):
        self.inventory = {}

    def add_item(self, item_id: int, name: str, quantity: int):
        if item_id in self.inventory:
            self.inventory[item_id].quantity += quantity
        else:
            self.inventory[item_id] = Item(item_id, name, quantity)
        return f"Item {name} added/updated with quantity {quantity}"

    def delete_item(self, item_id: int):
        if item_id in self.inventory:
            removed = self.inventory.pop(item_id)
            return f"Item {removed.name} (ID {item_id}) deleted"
        return f"No item found with ID {item_id}"

    def update_item(self, item_id: int, name: str = None, quantity: int = None):
        if item_id not in self.inventory:
            return f"No item found with ID {item_id}"
        if name:
            self.inventory[item_id].name = name
        if quantity is not None:
            self.inventory[item_id].quantity = quantity
        return f"Item {item_id} updated"

    def show_inventory(self):
        if not self.inventory:
            return "Inventory is empty."
        return {item_id: vars(item) for item_id, item in self.inventory.items()}


agent = InventoryAgent()

print(agent.add_item(1, "Hammer", 10))
print(agent.add_item(2, "Drill", 5))
print(agent.update_item(1, quantity=15))
print(agent.delete_item(2))
print(agent.show_inventory())

