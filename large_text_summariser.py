import os
import sys
from dotenv import load_dotenv
load_dotenv()
import anthropic
from anthropic import Anthropic
client = Anthropic(api_key=os.getenv("anthropic_key"))
summary_list=[]
int_tokens=0
out_tokens=0
PRICE_PER_M_INPUT=1
PRICE_PER_M_OUTPUT=5
def summary(text_sum,max_tokens,system):
    while True:
        try:
            return client.messages.create(
                model="claude-haiku-4-5",
                max_tokens=max_tokens,
                system= system,
                messages=[{"role":"user","content": text_sum}]
            )
        except anthropic.APIConnectionError:
            input("[No connection. Check internet, press Enter to retry] ")
        except anthropic.APIStatusError as e:
            if e.status_code in (429, 500, 502, 503, 529):
                input(f"[Temporary issue {e.status_code}. Press Enter to retry] ")
            else:
                raise SystemExit(f"[{type(e).__name__}] status {e.status_code}: {e}")
def chunking(text,size):
    chunks= []
    for i in range (0,len(text),size):
        chunks.append(text[i:i+size])
    return chunks
if __name__ == "__main__":
    if len(sys.argv) > 1:
        try:
            with open(sys.argv[1], "r",encoding= "utf-8") as f:
                file = f.read()
        except FileNotFoundError:
            raise SystemExit("[a file was given, but it doesn't exist]")
        text_limit = 50000  # raise text_limit for large text file.put text_limit=len(file)
        file = file[:text_limit]
        response = chunking(file, 8000)
        for index, chunk in enumerate(response):
            claude_response = summary(chunk, 1000,"summarise in one tight paragraph. no preamble")
            summary_list.append(claude_response.content[0].text)
            int_tokens += claude_response.usage.input_tokens
            out_tokens += claude_response.usage.output_tokens
            print(f"summarised part {index + 1}")
        if len(response)==1:
            with open("summary.txt", 'w', encoding="utf-8") as f:
                f.write(summary_list[0])
        else:
            variable_one = summary(" ".join(summary_list), 4000,"Combine these into a thorough one to two pager(can increase pages if long document), format- bullet points.")
            claude_response_one = variable_one.content[0].text
            int_tokens += variable_one.usage.input_tokens
            out_tokens += variable_one.usage.output_tokens
            with open("summary.txt", 'w', encoding="utf-8") as f:
                f.write(claude_response_one)
        cost= (int_tokens / 1_000_000 * PRICE_PER_M_INPUT) + (
                    out_tokens / 1_000_000 * PRICE_PER_M_OUTPUT)
        print(f"cost=${cost}")

    else:
        raise SystemExit("[NO filename was typed] ")
