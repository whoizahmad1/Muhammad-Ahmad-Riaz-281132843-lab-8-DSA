class BSTNode:
    def __init__(self, key, data=None):
        self.key = key
        self.data = data
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None
        self.size = 0

    def insert(self, key, data=None):
        new_node = BSTNode(key, data)
        if not self.root:
            self.root = new_node
            self.size += 1
            return
        
        current = self.root
        while True:
            if key < current.key:
                if current.left is None:
                    current.left = new_node
                    self.size += 1
                    break
                current = current.left
            else:
                if current.right is None:
                    current.right = new_node
                    self.size += 1
                    break
                current = current.right

    def delete(self, key):
        parent = None
        current = self.root
        
        #parent
        while current and current.key != key:
            parent = current
            if key < current.key:
                current = current.left
            else:
                current = current.right

        if not current:
            return  print('Node not found')
        
        #no children
        if not current.left and not current.right:
            if parent:
                if parent.left == current:
                    parent.left = None
                else:
                    parent.right = None
            else:
                self.root = None

        #one child
        elif current.left is None:
            if parent:
                if parent.left == current:
                    parent.left = current.right
                else:
                    parent.right = current.right
            else:
                self.root = current.right
        elif current.right is None:
            if parent:
                if parent.left == current:
                    parent.left = current.left
                else:
                    parent.right = current.left
            else:
                self.root = current.left

        #two children
        else:
            successor_parent = current
            successor = current.right
            while successor.left:
                successor_parent = successor
                successor = successor.left

            current.key, current.data = successor.key, successor.data

            if successor_parent.left == successor:
                successor_parent.left = successor.right
            else:
                successor_parent.right = successor.right
        
        self.size -= 1

    def search(self, key):
        current = self.root
        while current:
            if current.key == key:
                return current
            elif key < current.key:
                current = current.left
            else:
                current = current.right
        return None

    def minValueNode(self, node):
        current = node
        while current.left:
            current = current.left
        return current

    def inorder(self):
        stack = []
        current = self.root
        while stack or current:
            while current:
                stack.append(current)
                current = current.left
            current = stack.pop()
            print(current.key, end=' ')
            current = current.right
        print()

    def preorder(self):
        if not self.root:
            return
        stack = [self.root]
        while stack:
            current = stack.pop()
            print(current.key, end=' ')
            if current.right:
                stack.append(current.right)
            if current.left:
                stack.append(current.left)
        print()

    def postorder(self):
        if not self.root:
            return
        stack1 = [self.root]
        stack2 = []
        while stack1:
            current = stack1.pop()
            stack2.append(current)
            if current.left:
                stack1.append(current.left)
            if current.right:
                stack1.append(current.right)
        
        while stack2:
            print(stack2.pop().key, end=' ')
        print()

    def getParent(self, key):
        if not self.root:
            return None
        current = self.root
        parent = None
        while current:
            if current.key == key:
                return parent
            parent = current
            if key < current.key:
                current = current.left
            else:
                current = current.right
        return None

    def height(self):
        if not self.root:
            return -1
        stack = [(self.root, 0)]
        max_height = -1
        while stack:
            node, depth = stack.pop()
            if node:
                max_height = max(max_height, depth)
                stack.append((node.left, depth + 1))
                stack.append((node.right, depth + 1))
        return max_height
        

# Example usage:
bst = BST()
bst.insert(8)
bst.insert(3)
bst.insert(1)
bst.insert(6)
bst.insert(7)
bst.insert(10)
bst.insert(14)
bst.insert(4)

print("Inorder traversal:")
bst.inorder()

print("Preorder traversal:")
bst.preorder()

print("Postorder traversal:")
bst.postorder()

print("Search for key 6:")
found = bst.search(6)
print("Found" if found else "Not found")

print("Parent of 6:")
parent = print(bst.getParent(6))
