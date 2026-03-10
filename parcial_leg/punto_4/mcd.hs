import Data.Time.Clock

mcd :: Integer -> Integer -> Integer
mcd a b
    | b == 0 = a
    | otherwise = mcd b (a `mod` b)

repetir :: Int -> Integer -> Integer
repetir 0 acc = acc
repetir n acc =
    let x = mcd 1836311903 1134903170
    in x `seq` repetir (n-1) (acc + x)

main :: IO ()
main = do
    inicio <- getCurrentTime

    let resultado = repetir 500000000 0

    fin <- resultado `seq` getCurrentTime

    print resultado
    putStrLn ("Tiempo Haskell: " ++ show (diffUTCTime fin inicio))
