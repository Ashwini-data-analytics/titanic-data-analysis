import numpy as np
import pandas as pd
URL="https://raw.githubusercontent.com/mwaskom/seaborn-data/refs/heads/master/titanic.csv"

def load_and_clean():
    df_titanic=pd.read_csv(URL)
    #Standadize column names
    df_titanic.columns=df_titanic.columns.str.strip().str.lower()
    #Remove duplicates
    df_titanic=df_titanic.drop_duplicates().copy()

    #converts numeric fields
    numeric_columns=['survived','pclass','age','sibsp','parch','fare']
    for column in numeric_columns:
        df_titanic[column]=pd.to_numeric(df_titanic[column],errors="coerce")

    #Impute missing age using pclass and sex median
    df_titanic['age']=df_titanic.groupby(['pclass','sex'])['age'].transform(lambda x:x.fillna(x.median()))

    #overall fallback median
    df_titanic['age']=df_titanic['age'].fillna(df_titanic['age'].median())

    #Impute embarkation fields with mode
    df_titanic['embarked']=df_titanic['embarked'].fillna(df_titanic['embarked'].mode()[0])
    df_titanic['embark_town']=df_titanic['embark_town'].fillna(df_titanic['embark_town'].mode()[0])

    #missing deck
    df_titanic['deck']=df_titanic['deck'].fillna('Unknown')

    #Replace non positive fare with pclass median
    class_fare_median=df_titanic.groupby('pclass')['fare'].transform("median")
    df_titanic.loc[df_titanic['fare']<= 0,'fare']= class_fare_median

    #Feature engineering
    #family size
    df_titanic['family_size']=df_titanic['sibsp']+df_titanic['parch']+1
    #is alone
    df_titanic['is_alone']=(df_titanic['family_size']==1).astype(int)
    #age band
    df_titanic['age_band']=pd.cut(df_titanic['age'],bins=[0,12,18,35,60,90],labels=["Child","Teen","Young Adult","Adult","Senior"],include_lowest=True)

    #fare band
    df_titanic['fare_band']=pd.qcut(df_titanic['fare'],q=4,labels=["Low","Medium","High","Very High"],duplicates='drop')
    #passenger category
    df_titanic["passenger_category"] = np.select(
        [
            (df_titanic["age"] < 18) & (df_titanic["sex"] == "male"),
            (df_titanic["age"] < 18) & (df_titanic["sex"] == "female"),
            (df_titanic["age"] >= 18) & (df_titanic["sex"] == "male"),
            (df_titanic["age"] >= 18) & (df_titanic["sex"] == "female")
        ],
        [
            "Child Male",
            "Child Female",
            "Adult Male",
            "Adult Female"
        ],
        default="Unknown"
    )

    #Remove redundant columns
    df_titanic = df_titanic.drop(columns=['alive','class'])

    df_titanic=df_titanic.drop_duplicates().copy()

    #Save cleaned dataset
    df_titanic.to_csv("data/cleaned_titanic.csv",index=False)
    return df_titanic


def validate(df):

    required={'survived','pclass','sex','age','fare','family_size'}
    assert required.issubset(df.columns),"Required columns are missing"
    assert df.duplicated().sum() == 0, "Duplicates remain"
    assert df["survived"].isin([0,1]).all(),"Invalid target values"
    assert df["pclass"].isin([1,2,3]).all(),"Invalid passenger class"
    assert df['age'].between(0,100).all(),"Age outside valid range"
    assert (df['fare']>0).all(),"Fare must be positive"
    assert df[list(required)].isna().sum().sum() == 0,"Critical nulls remain"
    return True

def quality_report(raw,clean):
    return pd.DataFrame({
        "metric":["rows","duplicate_rows","missing_cells"],
        "before":[len(raw),raw.duplicated().sum(),raw.isna().sum().sum()],
        "after":[len(clean),clean.duplicated().sum(),clean.isna().sum().sum()]})