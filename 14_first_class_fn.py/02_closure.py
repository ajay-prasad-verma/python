def logger(msg):
    def log_message():
        print("log:", msg)

    return log_message


log_hi = logger("Hi")
log_hi()


print("-----------------------")

def html_tag(tag):
    def wrap_text(msg):
        print(f"<{tag}>{msg}<{tag}>")
    
    return wrap_text


print_h1 = html_tag('h1')
print_h1("Test Headline!")
print_h1("Subheading")


print_p = html_tag('p')
print_p("Text paragraph")