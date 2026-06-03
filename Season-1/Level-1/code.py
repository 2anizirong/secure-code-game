'''
Welcome to Secure Code Game Season-1/Level-1!

Follow the instructions below to get started:

1. tests.py is passing but code.py is vulnerable
2. Review the code. Can you spot the bug?
3. Fix the code but ensure that tests.py passes
4. Run hack.py and if passing then CONGRATS!
5. If stuck then read the hint
6. Compare your solution with solution.py
'''

from collections import namedtuple

# namedtuple로 만듦
Order = namedtuple('Order', 'id, items')            # 아이템을 실제로 주문
Item = namedtuple('Item', 'type, description, amount, quantity')        # 아이템 타입, 설명, 수량, 가격

# 주문한 거 검증하는 함수
def validorder(order: Order):
    # 총 합계
    net = 0

    for item in order.items:
        if item.type == 'payment':
            net += item.amount
        elif item.type == 'product':
            net -= item.amount * item.quantity
        else:
            return "Invalid item type: %s" % item.type

    if net != 0:
        return "Order ID: %s - Payment imbalance: $%0.2f" % (order.id, net)
    else:
        return "Order ID: %s - Full payment received!" % order.id
    
# 주문을 했는데 주문했을 때 내역과 값이 같은지 확인 -> validator의 목적