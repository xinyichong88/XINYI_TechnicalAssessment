# Time Series Sales Forecasting
Forecasts total daily sales for the next 3 months (2018-01-01 to 2018-03-31) using the dataset (10 stores, 50 items, daily sales from 2013 to 2017)
[Store Item Demand Forecasting Challenge](https://www.kaggle.com/competitions/demand-forecasting-kernels-only/data) 

## Approach
1. Prepare data through importing libraries, datasets and convert datetime and summed sales across all stores and items into a total daily sales.
2. Explore the dataset by plotting overall trend, average sales by weekday and month. Patterns showed that overall trends increase over the year, a weekly pattern showing the average highest sales on Sunday and a yearly pattern where July is peak. Repeating patterns here led to choose a model that handles seasonality.
3. Validation split that was only the last 90 days as validation data to match the 3 month forecast horizon. The split is by time to ensure no future information does not leak into training.
4. Baseline is to act as a reference point to predict each validation day with the sales on the day that is one year before.
5. Prophet model was trained using historical sales data to forecast future sales. MAE, RMSE and MAPE were used to evaluate the model's forecasting accuracy and measure the prediction errors.
6. Final forecast was done through retraining Prophet on all the data with the same settings and forecast the next 90 days.

## Feature Engineering and Modelling Choices
1. Aggregate to total daily sales - reduces 500 store-item series to one manageable series
2. Complete daily index (asfreq("D")) - ensure there is no gap between time series of each index
3. Weekly seasonality - weekday chart shows a clear and repeating weekly pattern
4. Yearly seasonality - month chart shows a clear yearly pattern
5. Daily seasonality - set as false as there is no pattern within a day
6. Multiplicative seasonality - the seasonal effect scales with the sales level
7. US holiday - holidays can cause sales spikes, dataset doesn't mention contry so this is assumption
8. Validation split - prevents future data from leaking into training data

## Technologies
Jupyter Notebook, Pandas, Numpy, Matplotlib, Prophet, Python
