import pandas as pd

def count_score(csv_path):
    """
    Get from:
        Rubric breadown report -> download csv
    """
    # open csv
    df = pd.read_csv(csv_path, header=None)
    # delete the first 5 rows
    df = df.iloc[7:]
    # create output csv
    new_csv = pd.DataFrame(columns=["Name", "Overall Score", "Divided Score", "Corrected Score"])
    # get the names
    names = [f"{x} {y}" for x, y in zip(df[1], df[2])]
    new_csv["Name"] = names
    # get the overall score
    print(df[6])
    score = [int(q)+int(w)+int(e)+int(r)+int(t)+int(y)+int(u)+int(i)+int(o)+int(p)+int(a)+int(s) for q,w,e,r,t,y,u,i,o,p,a,s in zip(df[6],df[9],df[12],df[15],df[18],df[21],df[24],df[27],df[30],df[33],df[36],df[39])]
    new_csv["Overall Score"] = score
    # divide overall score over 12
    div = [int(x / 12 + 0.5) for x in score]
    new_csv["Divided Score"] = div
    # add conditions 
    for i, score in enumerate(new_csv["Overall Score"]):
        zipped = zip(df[6][i+7],df[9][i+7],df[12][i+7],df[15][i+7],df[18][i+7],df[21][i+7],df[24][i+7],df[27][i+7],df[30][i+7],df[33][i+7],df[36][i+7],df[39][i+7])
        # check if 1s in the scores
        if score >= 54:
            if any(item in {"1", "2", "3"} for tup in zipped for item in tup):
                new_csv["Corrected Score"][i] = 4
            elif df[6][i+7] != "5":
                new_csv["Corrected Score"][i] = 4
            else:
                new_csv["Corrected Score"][i] = 5
        elif score >= 42 and score <= 53:
            if any(item in {"1", "2"} for tup in zipped for item in tup):
                new_csv["Corrected Score"][i] = 3
            elif df[6][i+7] != "4" and df[6][i+7] != "5":
                new_csv["Corrected Score"][i] = 3
            else:
                new_csv["Corrected Score"][i] = 4
        elif score >= 30 and score <= 41:
            if any(item in {"1"} for tup in zipped for item in tup):
                new_csv["Corrected Score"][i] = 2
            elif df[6][i+7] != "4" and df[6][i+7] != "3":
                new_csv["Corrected Score"][i] = 2
            else:
                new_csv["Corrected Score"][i] = 3
        else:
            new_csv["Corrected Score"][i] = new_csv["Divided Score"][i]
    # sort by name
    new_csv = new_csv.sort_values(by='Name')
    # write to csv file
    new_csv.to_csv('analisys.csv', index=False)

if __name__ == "__main__":
    count_score("rubric.csv")