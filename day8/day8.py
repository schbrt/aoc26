PASSWORD_START=60#1568
PASSWORD_LENGTH=8#16
SEED="123456789" #"wsgmctdp"

def build(seed, min_length) -> str:
    output = seed
    i = 0
    while len(output) < min_length:
        slice = output[i:2*i+1]
        output += slice[::-1]
        print(output)
        i += 1

    return output

if __name__ == "__main__":
    l = PASSWORD_START + PASSWORD_LENGTH
    #print(build(SEED, l)[1567:1567+16])
    print(build(SEED, l)[PASSWORD_START-1:PASSWORD_START+PASSWORD_LENGTH-1])
