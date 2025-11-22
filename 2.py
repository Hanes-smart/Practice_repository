a = ['hanes harini']
u = [item.split( ) for item in a]
print(u)

class Node:
    def __init__(self,data=None,next=None):
        self.data=data
        self.next=next

class Linkedlist:
    def __init__(self):
        self.head =None

    def add_node(self,data):
        if self.head is None:
            self.head =Node(data,None)
            return

        itr = self.head
        while itr.next:
            itr = itr.next
        itr.next = Node(data,None)

    def get_len(self):
        itr =self.head
        count =0
        while itr:
            itr = itr.next
            count += 1
        print(count)

    def merge(self,p,q):

        p_curr = p.head
        q_curr = q.head
        # swap their positions until one
        # finishes off
        while p_curr != None and q_curr != None:
            # Save next pointers
            p_next = p_curr.next
            q_next = q_curr.next

            # make q_curr as next of p_curr
            # change next pointer of q_curr
            q_curr.next = p_next
            p_curr.next = q_curr

            # update current pointers for next
            # iteration
            p_curr = p_next
            q_curr = q_next
            q.head = q_curr


def print(self):
        if self.head is None:
            print("Empty")

        itr =self.head
        llstr =''
        while itr:
            llstr+= str(itr.data) +'-->'
            itr =itr.next
        print(llstr)

ll1= Linkedlist()
ll2= Linkedlist()

ll1.add_node(231)
ll1.add_node(43)
ll1.add_node(87)
ll1.add_node(92)
ll1.add_node(71)

ll2.add_node(1)
ll2.add_node(1)
ll2.add_node(3)
ll2.add_node(2)
ll2.add_node(71)
ll1.get_len()
ll2.get_len()



