import pandas as pd

def make_it_easier(csv_path):
    """
    Function that takes in the csv path to a calendly eventes
    exported csv and orders them alphabetically and deletes all 
    remaining information
    """
    # read dataframe
    df = pd.read_csv(csv_path)
    # create new csv
    new_df = pd.DataFrame(columns=["Fellow Name", "Interviewer Name"])
    new_df["Interviewer Name"] = df["User Name"]
    new_df["Fellow Name"] = df["Invitee Name"]
    # sort alphabetically
    new_df = new_df.sort_values(by="Fellow Name")
    # write to csv file
    new_df.to_csv('interviews.csv', index=False)

if __name__ == "__main__":
    make_it_easier("events-export.csv")