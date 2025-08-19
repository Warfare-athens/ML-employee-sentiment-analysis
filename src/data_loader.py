
import pandas as pd
from datetime import datetime

def load_csv_data(file_path='data/test.csv'):
    """
    Load employee email data from CSV file
    
    Expected CSV columns:
    - employee_email: email address of sender
    - date: date of message (MM/DD/YYYY format)  
    - subject: email subject line
    - message: email content
    """
    try:
        df = pd.read_csv(file_path)
        
        # Convert date column
        df['date'] = pd.to_datetime(df['date'], format='%m/%d/%Y')
        
        # Extract employee name from email
        df['employee'] = df['employee_email'].str.split('@').str[0]
        
        print(f"✅ Data loaded successfully!")
        print(f"Shape: {df.shape}")
        print(f"Columns: {list(df.columns)}")
        
        return df
        
    except FileNotFoundError:
        print("❌ CSV file not found. Please place test.csv in the data/ folder")
        return None
    except Exception as e:
        print(f"❌ Error loading data: {str(e)}")
        return None

def load_sample_data():
    """Load sample data for testing (based on provided paste)"""
    data = {
        'subject': [
            "EnronOptions Update!",
            "(No Subject)",
            "Phone Screen Interview - Shannon L. Burnham",
            "RE: My new work email",
            "Bet",
            "RE: Favor",
            "MG Inventory Summaries",
            "Forgot the Attachment",
            "Garvin Brown - AXIA Sr. Power Scheduler",
            "More Dallas ASE Information",
            "UBSW Orientation - Thursday",
            "Re: family reunion",
            "(No Subject)",
            "Re: trades",
            "Re: your 2nd round pick",
            "(No Subject)",
            "Game at 8",
            "RE: Southern Union Galveston/Pt. Arthur",
            "RE: Transmission Agreements Meeting",
            "Throughput Info",
            "FirstEnergy System Info",
            "Desk Info Sheet",
            "Kennison",
            "Call Laddie for house party",
            "Re: Visit",
            "Re: Texas Counterparties",
            "FW: Tahoe",
            "the ballot",
            "Re: The Pictures",
            "Re: Any luck?",
            "Candidate Contact Information",
            "Enron Management Conference",
            "Commissioner.COM trade decision",
            "vacation plans",
            "Interview Schedule for John Franklin",
            "Background for Hourly Positions",
            "NEW VERSION OF THE VIEW DATA DATABASE",
            "Re: Question",
            "DynegyDirect",
            "Re: Continental Power",
            "Re: Fw: interesting ...",
            "Re: The Pictures",
            "Re: GAME WEDNESDAY @ 7:00",
            "Re:",
            "PX Credits",
            "Update on review work on feeds"
        ],
        'message': [
            "EnronOptions Announcement We have updated the EnronOptions program web site with new information including grant prices and eligibility details.",
            "Unfortunately, today is not going to work for the meeting. How about Monday, Feb 26 from 1:00 - 2:30 pm?",
            "Phone interview scheduled for Wednesday, June 06, 2001 10:00 AM-11:00 AM",
            "we were thinking papasitos again at around 8",
            "Since you never gave me the $20 for the last bet, I figured I would give you the chance to go double or nothing.",
            "sure, just call me the bank that delivers. we will probably be out around 6:30-7",
            "Inventory summaries for both MGL and MGMCC as of May 31, 2000 have been posted",
            "Please print attachment and make sure that email addresses are included for the students.",
            "Please advise me of your interest in Garvin's experience. Thanks, Johnny",
            "The start time for Tuesday morning has been changed from 9am to 8am. Breakfast will be served at 7:30.",
            "Orientation will be split into two sessions. We encourage all of you to attend your designated session.",
            "i will go",
            "Please remove me from your email list.",
            "kiss my ass now bitch!",
            "its called bargaining, how is me giving up a 2 and a 3 good for me?",
            "I know we've made good progress but I continue to receive most reports after 9:00 a.m., which is too late.",
            "for your info . . . how are you today?",
            "She's probably fucking wrong!",
            "Are you available to attend this meeting today to discuss the going forward plan?",
            "Any news on this data?",
            "FirstEnergy System has assigned its transmission assets to American Transmission Systems, Inc.",
            "T.Jae Black East Power Trading Assistant contact information provided",
            "I bid $5 for Eddie Kennison.",
            "Call list for house party with family and friends",
            "I thoroughly enjoyed your visit as well. It has been too long since we got together.",
            "So, do I need to look at those counterparties with closed status?",
            "I forgot to mention that lift tickets are about $55/person per day.",
            "Here is the original ballot information and what it means",
            "my dad has those and hasn't sent them yet",
            "Buried with Shankman today. I will email you tomorrow.",
            "Please disregard the previous list. The telephone numbers were not sorted correctly.",
            "Invitations have been mailed to all VPs for the annual Enron Management Conference.",
            "The trade request has been vetoed by the commissioner.",
            "I always compile a contact list during holidays. Just let me know appropriate contacts.",
            "Please find the interview packet for the above-referenced candidate.",
            "Lloyd, Don and I would like to see the following background for hourly positions.",
            "There is a new version of the database. Please install the update.",
            "Can't remember what the question was! Thanks for following up.",
            "Your DynegyDirect access has been completed. User credentials provided.",
            "Thanks for the update. It will be great to have you back in Houston.",
            "have fun on your trip to palm springs. you live a tough life don't you?",
            "my dad has those and hasn't sent them yet",
            "now, now - you didn't look that great against UTEP. we will see what happens",
            "i say el tiempo",
            "I had meant to include you on the original distribution.",
            "FYI"
        ],
        'date': [
            '5/10/2010', '7/29/2010', '7/25/2011', '3/25/2010', '5/21/2011',
            '10/23/2011', '4/5/2010', '4/21/2010', '2/7/2010', '2/6/2010',
            '2/13/2010', '1/12/2010', '1/21/2011', '9/24/2010', '4/14/2011',
            '8/12/2011', '7/1/2011', '7/7/2010', '12/18/2011', '9/28/2010',
            '9/3/2010', '5/19/2011', '7/8/2010', '5/25/2010', '10/15/2011',
            '9/2/2010', '11/6/2010', '7/30/2011', '10/16/2010', '5/31/2011',
            '9/13/2010', '4/12/2010', '11/12/2010', '4/14/2010', '9/22/2011',
            '5/9/2011', '6/3/2010', '4/13/2011', '2/14/2011', '4/20/2011',
            '12/4/2010', '5/11/2010', '8/15/2011', '7/10/2010', '8/4/2011',
            '3/24/2011'
        ],
        'employee_email': [
            'sally.beck@enron.com', 'eric.bass@enron.com', 'sally.beck@enron.com',
            'johnny.palmer@enron.com', 'lydia.delgado@enron.com', 'eric.bass@enron.com',
            'kayne.coulter@enron.com', 'patti.thompson@enron.com', 'sally.beck@enron.com',
            'kayne.coulter@enron.com', 'rhonda.denton@enron.com', 'patti.thompson@enron.com',
            'patti.thompson@enron.com', 'don.baughman@enron.com', 'john.arnold@enron.com',
            'don.baughman@enron.com', 'rhonda.denton@enron.com', 'sally.beck@enron.com',
            'eric.bass@enron.com', 'johnny.palmer@enron.com', 'eric.bass@enron.com',
            'don.baughman@enron.com', 'bobette.riner@ipgdirect.com', 'don.baughman@enron.com',
            'kayne.coulter@enron.com', 'john.arnold@enron.com', 'don.baughman@enron.com',
            'john.arnold@enron.com', 'john.arnold@enron.com', 'sally.beck@enron.com',
            'eric.bass@enron.com', 'sally.beck@enron.com', 'patti.thompson@enron.com',
            'john.arnold@enron.com', 'rhonda.denton@enron.com', 'lydia.delgado@enron.com',
            'john.arnold@enron.com', 'johnny.palmer@enron.com', 'rhonda.denton@enron.com',
            'bobette.riner@ipgdirect.com', 'bobette.riner@ipgdirect.com', 'rhonda.denton@enron.com',
            'sally.beck@enron.com', 'don.baughman@enron.com', 'sally.beck@enron.com',
            'patti.thompson@enron.com'
        ]
    }
    
    df = pd.DataFrame(data)
    return df

def validate_data(df):
    """Validate that the dataset has required columns"""
    required_columns = ['employee_email', 'date', 'message']
    missing_columns = [col for col in required_columns if col not in df.columns]
    
    if missing_columns:
        print(f"⚠️ Missing required columns: {missing_columns}")
        return False
    
    print("✅ Data validation passed!")
    return True