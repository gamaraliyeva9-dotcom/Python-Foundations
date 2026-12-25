
# tickets = {}
# queue = []
# stack = []

# def create_ticket(customer, problem):
#     ticket_id = len(tickets) + 1
#     tickets[ticket_id] = {
#         "customer": customer,
#         "problem": problem,
#         "status": "open"
#     }
#     queue.append(ticket_id)
#     return ticket_id

# def process_next():
#     if not queue:
#         raise IndexError("Queue is empty")
#     ticket_id = queue.pop(0)
#     tickets[ticket_id]["status"] = "closed"
#     stack.append(ticket_id)
#     return ticket_id

# def find_ticket(ticket_id):
#     if ticket_id not in tickets:
#         raise KeyError("Ticket is not found")
#     return tickets[ticket_id]

# def reopen_last():
#     if not stack:
#         raise IndexError("Stack is empty")
#     ticket_id = stack.pop()
#     tickets[ticket_id]["status"] = "open"
#     queue.append(ticket_id)
#     return ticket_id

