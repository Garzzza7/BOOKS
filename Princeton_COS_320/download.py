import requests

LINKS: list[str] = [
    "https://www.cs.princeton.edu/courses/archive/spring16/cos320/lectures/01-Introduction.pdf",
    "https://www.cs.princeton.edu/courses/archive/spring16/cos320/lectures/FunctionalProgrammingPrimer1.pdf",
    "https://www.cs.princeton.edu/courses/archive/spring16/cos320/lectures/02-Lexing.pdf",
    "https://www.cs.princeton.edu/courses/archive/spring16/cos320/lectures/03-Parsing.pdf",
    "https://www.cs.princeton.edu/courses/archive/spring16/cos320/lectures/04-AbstractSyntax.pdf",
    "https://www.cs.princeton.edu/courses/archive/spring16/cos320/lectures/05-Types.pdf",
    "https://www.cs.princeton.edu/courses/archive/spring16/cos320/lectures/06-ActivationRecords.pdf",
    "https://www.cs.princeton.edu/courses/archive/spring16/cos320/lectures/07-IR.pdf",
    "https://www.cs.princeton.edu/courses/archive/spring16/cos320/lectures/08-InstructionSelection.pdf",
    "https://www.cs.princeton.edu/courses/archive/spring16/cos320/lectures/09-ControlFlow.pdf",
    "https://www.cs.princeton.edu/courses/archive/spring16/cos320/lectures/10-DFAnalysis.pdf",
    "https://www.cs.princeton.edu/courses/archive/spring16/cos320/lectures/11-Loops.pdf",
    "https://www.cs.princeton.edu/courses/archive/spring16/cos320/lectures/12-RegisterAllocation.pdf",
    "https://www.cs.princeton.edu/courses/archive/spring16/cos320/lectures/14-Scheduling.pdf",
    "https://www.cs.princeton.edu/courses/archive/spring16/cos320/lectures/15-SSA.pdf",
    "https://www.cs.princeton.edu/courses/archive/spring16/cos320/lectures/16-FunctionsAndObjects.pdf",
]


for link in LINKS:
    name: str = link.split("/")[8]
    response = requests.get(link)
    print("Downloading: ", name)
    with open(name, "wb") as f:
        f.write(response.content)
    print(name, " done !!!")
print("ALL DONE !!!")
