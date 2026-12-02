import "day1input.txt" as input : Str

main! = |_args| {
    freqs = count_freqs(input)
    bot = bot3(freqs)?
    echo!(bot.fold(1, U64.times).to_str())
    Ok({})
}

count_freqs : Str -> Dict(Str, U64)
count_freqs = |input_str| {
    split = Str.split_on(input_str, "\n")
    var $counts = Dict.empty()
    for val in split {
        if !val.is_empty() {
            $counts = $counts.update(val, |v| match v {
                Ok(n) => Ok(n + 1)
                Err(_) => Ok(1)
            })
        }
    }
    $counts
}

top3 : Dict(Str, U64) -> Try(List(U64), [BadNumStr])
top3 = |freqs| {
    freq_list = Dict.to_list(freqs)
    freq_list |> List.sort_by_reversed(|t| t.1) |> List.take_first(3) |> List.map_try(|t| U64.from_str(t.0))
}


bot3 : Dict(Str, U64) -> Try(List(U64), [BadNumStr])
bot3 = |freqs| {
    freq_list = Dict.to_list(freqs)
    freq_list |> List.sort_by(|t| t.1) |> List.take_first(3) |> List.map_try(|t| U64.from_str(t.0))
}
