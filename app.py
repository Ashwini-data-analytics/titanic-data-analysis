
from flask import Flask,jsonify,request,make_response
import pandas as pd
from preprocessing import load_and_clean,validate
from analysis import  build_insights

app = Flask(__name__)
df=load_and_clean()
validate(df)


@app.get("/api/head")
def head():
    return jsonify(df.head().to_dict("records"))

@app.get("/api/info")
def info():
    return jsonify({"rows":len(df),"columns":len(df.columns),"column_names":df.columns.to_list(),"data_types":df.dtypes.astype(str).to_dict(),"missing_values":df.isna().sum().to_dict()})

@app.get("/api/describe")
def describe():
    return jsonify(df.describe().to_dict())
@app.get("/api/health")
def health():
    return jsonify({"status":"ok","rows":len(df)})

@app.get("/api/summary")
def summary():
    return jsonify({"rows":len(df),"columns":len(df.columns),"missing_values":int(df.isnull().sum().sum()),"overall_survival_rate":round(float(df['survived'].mean()),4)})

@app.get("/api/insights")
def insights():
    return jsonify(build_insights(df))

@app.get("/api/passengers")
def passengers():
    result = df.copy()

    sex = request.args.get("sex")
    pclass = request.args.get("pclass", type=int)
    survived = request.args.get("survived", type=int)
    page=request.args.get("page",default=1,type=int)
    limit=request.args.get("limit",default=20,type=int)
    if page <1: return jsonify({"error":"page must be at least 1"}),400
    if limit <1: return jsonify({"error":"limit must be at least 1"}),400
    limit=min(limit,100)





    if sex:
        if sex not in {"male", "female"}:
            return jsonify({"error": "sex must be male or female"}), 400
        result = result[result["sex"] == sex]

    if pclass is not None:
        if pclass not in {1, 2, 3}:
            return jsonify({"error": "pclass must be 1, 2, or 3"}), 400
        result = result[result["pclass"] == pclass]

    if survived is not None:
        if survived not in {0, 1}:
            return jsonify({"error": "survived must be 0 or 1"}), 400
        result = result[result["survived"] == survived]

    offset=(page-1)*limit
    return jsonify({"count":len(result),
                    "page":page,
                    "limit":limit,
                    "total_pages":(len(result)+limit-1) // limit,
                    "records":result.iloc[offset:offset+limit].to_dict("records")})

@app.get("/api/passengers/csv")
def passengers_csv():
    result = df.copy()

    sex = request.args.get("sex")
    pclass = request.args.get("pclass", type=int)
    survived = request.args.get("survived", type=int)

    if sex:
        if sex not in {"male", "female"}:
            return jsonify({"error": "sex must be male or female"}), 400
        result = result[result["sex"] == sex]

    if pclass is not None:
        if pclass not in {1, 2, 3}:
            return jsonify({"error": "pclass must be 1, 2, or 3"}), 400
        result = result[result["pclass"] == pclass]

    if survived is not None:
        if survived not in {0, 1}:
            return jsonify({"error": "survived must be 0 or 1"}), 400
        result = result[result["survived"] == survived]

    csv_data = result.to_csv(index=False)
    response = make_response(csv_data)
    response.headers["Content-Type"] = "text/csv"
    response.headers["Content-Disposition"] = (
        "attachment; filename=titanic_passengers.csv"
    )

    return response


@app.errorhandler(404)
def not_found(_):
    return jsonify({"error":"endpoint not found"}),404


if __name__=="__main__":
    app.run(debug=True)

