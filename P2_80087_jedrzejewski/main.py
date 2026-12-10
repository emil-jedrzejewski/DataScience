import pandas as pd

df = pd.read_csv('data/KaggleV2-May-2016.csv')

print(df.shape)
print(df.info())
print(df.isnull().sum())

df['ScheduledDay'] = pd.to_datetime(df['ScheduledDay']).dt.normalize()
df['AppointmentDay'] = pd.to_datetime(df['AppointmentDay']).dt.normalize()

df['WaitingDays'] = (df['AppointmentDay'] - df['ScheduledDay']).dt.days

print(df[['Age', 'WaitingDays']].describe())