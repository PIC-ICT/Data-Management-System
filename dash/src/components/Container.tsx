import React, { PropsWithChildren } from "react"
import Header from "./Header";

const Container: React.FC<PropsWithChildren> = ({ children }) => {
    return (
        <main className="col-md-9 ms-sm-auto col-lg-10 px-md-4">
            <Header />
            {children}
        </main>
    )
}

export default Container;