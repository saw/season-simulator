import random
from tqdm import tqdm

def simulateGame(winOdds= 0.5):
    win = random.randint(1, 10000) <= winOdds * 10000
    return win

def simulateSeason(numGames=162, winOdds=0.3):
    numGames = 162
    
    wins = 0
    games = []

    todo = range(numGames)
    for _ in todo:
        result  = simulateGame(winOdds)
        # print('W' if result else 'L', end='')
        games.append(result)

    print()  # New line after season results
    wins = sum(games)
    longestStreak = 0
    currentStreak = 0

    # Calculate longest winning streak
    for game in games:
        if game:
            currentStreak += 1
            longestStreak = max(longestStreak, currentStreak)
        else:
            currentStreak = 0
    # longest losing streak
    longestLosingStreak = 0
    currentLosingStreak = 0

    for game in games:
        if not game:
            currentLosingStreak += 1
            longestLosingStreak = max(longestLosingStreak, currentLosingStreak)
        else:
            currentLosingStreak = 0

    losses = numGames - wins
    return wins, losses, longestStreak, longestLosingStreak

def main():
    numSimulations = 1000
    totalWins = 0
    totalLosses = 0
    totalLongestWinningStreak = 0
    totalLongestLosingStreak = 0
    winStreaks = []
    lossingStreaks = []
    seasonWins = []

    todo = range(numSimulations)
    for _ in tqdm(todo, desc="Simulating seasons"):
        wins, losses, longestWinningStreak, longestLosingStreak = simulateSeason(162, 0.5)
        totalWins += wins
        totalLosses += losses
        totalLongestWinningStreak += longestWinningStreak
        totalLongestLosingStreak += longestLosingStreak
        winStreaks.append(longestWinningStreak)
        lossingStreaks.append(longestLosingStreak)
        
        seasonWins.append(wins)

    avgWins = totalWins / numSimulations
    avgLosses = totalLosses / numSimulations
    avgLongestWinningStreak = totalLongestWinningStreak / numSimulations
    avgLongestLosingStreak = totalLongestLosingStreak / numSimulations

    bestRecord = max(seasonWins)
    worstRecord = min(seasonWins)

    print(f"After {numSimulations} simulations:")
    print(f"Average Wins: {avgWins:.2f}")
    print(f"Average Losses: {avgLosses:.2f}")
    print(f"Average Longest Winning Streak: {avgLongestWinningStreak:.2f}")
    print(f"Average Longest Losing Streak: {avgLongestLosingStreak:.2f}")
    print(f"Longest Winning Streak: {max(winStreaks)}")
    print(f"Longest Losing Streak: {max(lossingStreaks)}")
    print(f"Winning seasons (>= 82 wins): {sum(1 for w in seasonWins if w >= 82)} out of {numSimulations}")
    print(f"Best Season Record: {bestRecord}")
    print(f"Worst Season Record: {worstRecord}")

if __name__ == "__main__":
    main()
