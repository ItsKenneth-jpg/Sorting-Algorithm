class Node:
    def __init__(self, value: str):
        self.value = value
        self.left = None
        self.right = None


def build_kenneth_canon_tree() -> Node:
    # Exact tree structure:
    #         K
    #       /   \
    #      E     N
    #     / \     \
    #    C   H     Ñ
    #   /           \
    #  A             T
    #               /
    #              O
    root = Node("K")

    root.left = Node("E")
    root.left.left = Node("C")
    root.left.left.left = Node("A")
    root.left.right = Node("H")

    root.right = Node("N")
    root.right.right = Node("Ñ")
    root.right.right.right = Node("T")
    root.right.right.right.left = Node("O")

    return root


def preorder(node: Node | None, result: list[str]) -> list[str]:
    if node is not None:
        result.append(node.value)
        preorder(node.left, result)
        preorder(node.right, result)
    return result


def inorder(node: Node | None, result: list[str]) -> list[str]:
    if node is not None:
        inorder(node.left, result)
        result.append(node.value)
        inorder(node.right, result)
    return result


def postorder(node: Node | None, result: list[str]) -> list[str]:
    if node is not None:
        postorder(node.left, result)
        postorder(node.right, result)
        result.append(node.value)
    return result


def main() -> None:
    root = build_kenneth_canon_tree()

    print("Preorder (Root -> Left -> Right)")
    print(" → ".join(preorder(root, [])))

    print("Inorder (Left -> Root -> Right)")
    print(" → ".join(inorder(root, [])))

    print("Postorder (Left -> Right -> Root)")
    print(" → ".join(postorder(root, [])))


if __name__ == "__main__":
    main()