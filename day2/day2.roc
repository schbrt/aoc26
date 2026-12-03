# roygbvroygbv
# {r: 0, o: 1, y: 2, g: 3, b: 4, v: 5}
# rrbyg
# 6 4 4 1
# if i == i+1, n += 6, else n += d[i+1]-d[i]

import "day2input.txt" as input : Str

d : Dict(U8, I64)
d = Dict.from_list([
    ('r', 0),
    ('o', 1),
    ('y', 2),
    ('g', 3),
    ('b', 4),
    ('v', 5)
])

main! = |_args| {
    stride!(input)
    Ok({})
}

walk! = |_args| {
    bytes = input.trim().to_utf8()
    chars = if bytes.first() == Ok('r') bytes else ['r'].concat(bytes)
    shifted = chars.drop_first(1)
    res = List.map2(chars, shifted, |a, b| {
        match a==b {
            True => 6
            False => (((d.get(b) ?? 0 ) - (d.get(a) ?? 0)) + 6)%6
        }
    }).sum()
    echo!(Str.inspect(res))
}
#
# gogobvbvrry
# rrooyggbbvv
count_freqs : Str -> Dict(U8, U64)
count_freqs = |input_str| {
    var $counts = Dict.empty()
    for byte in input_str.to_utf8() {
        $counts = $counts.update(byte, |v| Ok((v ?? 0) + 1))
    }
    $counts
}

dist : U8, U8 -> I64
dist = |a, b| (((d.get(b) ?? 0) + 5 - (d.get(a) ?? 0)) % 6) + 1

stride! = |program| {
    freqs = count_freqs(program.trim())
    order = ['r', 'v', 'b', 'g', 'y', 'o']
    kept_order = order.keep_if(|color| freqs.contains(color))
    var $sum = 0
    var $pos = 'r'
    for color in kept_order {
        count = (freqs.get(color) ?? 0).to_i64_wrap()
        $sum = $sum + dist($pos, color) + 6 * (count - 1)
        $pos = color
    }
    echo!("${$sum.to_str()}\n")
}
