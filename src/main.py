from textnode import TextType, TextNode

def main():
    text1 = TextNode("This is some anchor text", TextType.LINK, "https://www.boot.dev")
    print(text1)

main()