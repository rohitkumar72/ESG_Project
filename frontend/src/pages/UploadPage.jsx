import { useState } from "react";

import api from "../services/api";


function UploadPage() {

    const [file, setFile] = useState(null);

    const [sourceType, setSourceType] =
        useState("SAP_FUEL");


    const handleUpload = async () => {

        const formData = new FormData();

        formData.append("file", file);

        formData.append(
            "tenant_id",
            1
        );

        formData.append(
            "source_type",
            sourceType
        );

        try {

            const response =
                await api.post(
                    "/ingestion/upload/",
                    formData
                );

            alert(
                "File uploaded successfully"
            );

            console.log(response.data);

        } catch (error) {

            console.error(error);

            console.log(error.response);

            alert(JSON.stringify(error.response.data))
        }
    };


    return (

        <div style={{ padding: "20px" }}>

            <h1>
                Upload ESG File
            </h1>

            <br />

            <input
                type="file"
                onChange={(e) =>
                    setFile(e.target.files[0])
                }
            />

            <br />
            <br />

            <select
                value={sourceType}
                onChange={(e) =>
                    setSourceType(
                        e.target.value
                    )
                }
            >

                <option value="SAP_FUEL">
                    SAP Fuel
                </option>

                <option value="ELECTRICITY">
                    Electricity
                </option>

                <option value="TRAVEL">
                    Travel
                </option>

            </select>

            <br />
            <br />

            <button onClick={handleUpload}>
                Upload
            </button>

        </div>
    );
}

export default UploadPage;