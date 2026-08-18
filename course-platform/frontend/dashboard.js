document.addEventListener(
    "DOMContentLoaded",
    initializeDashboard
);


async function initializeDashboard() {

    const token = getToken();
    const user = getUser();

    if (!token || !user) {

        window.location.href = "index.html";

        return;
    }


    document.getElementById("userName").innerText =
        user.name || "User";

    document.getElementById("welcomeName").innerText =
        user.name || "User";


    const role = String(
        user.role || ""
    ).toUpperCase();


    document.getElementById("userRole").innerText =
        role;


    if (role === "ADMIN") {

        showDashboard("adminDashboard");

        document.getElementById(
            "dashboardDescription"
        ).innerText =
            "Manage the learning platform and view reports.";

        loadAdminReports();

    }

    else if (role === "INSTRUCTOR") {

        showDashboard("instructorDashboard");

        document.getElementById(
            "dashboardDescription"
        ).innerText =
            "Create and manage your courses.";

        loadInstructorAccess();

    }

    else if (role === "STUDENT") {

        showDashboard("studentDashboard");

        document.getElementById(
            "dashboardDescription"
        ).innerText =
            "Browse courses, enroll and continue learning.";

        searchCourses();

    }

    else {

        alert("Unknown user role.");

        logout();

    }

}


function showDashboard(id) {

    document
        .querySelectorAll(".role-dashboard")
        .forEach(section => {

            section.style.display = "none";

        });


    document.getElementById(id)
        .style.display = "block";
}


/* ========================================
   ADMIN
======================================== */


async function loadAdminReports() {

    await loadCount(
        "/api/reports/courses/count",
        "courses",
        "totalCourses"
    );

    await loadCount(
        "/api/reports/enrollments/count",
        "enrollments",
        "totalEnrollments"
    );

    await loadCount(
        "/api/reports/completions/count",
        "completions",
        "totalCompletions"
    );

    await loadCount(
        "/api/reports/lessons/count",
        "lessons",
        "totalLessons"
    );

}


async function loadCount(
    endpoint,
    elementId,
    property
) {

    try {

        const response = await fetch(
            `${API}${endpoint}`,
            {
                headers: {
                    "Authorization":
                        `Bearer ${getToken()}`
                }
            }
        );


        if (!response.ok) {

            document.getElementById(
                elementId
            ).innerText = "0";

            return;
        }


        const data =
            await response.json();


        document.getElementById(
            elementId
        ).innerText =
            data[property] || 0;


    } catch (error) {

        console.error(error);

    }

}


async function loadPopularCourse() {

    try {

        const response = await fetch(
            `${API}/api/reports/popular-course`,
            {
                headers: {
                    "Authorization":
                        `Bearer ${getToken()}`
                }
            }
        );


        const data =
            await response.json();


        document.getElementById(
            "reportResult"
        ).innerHTML = `
            <div class="result-card">
                <h4>Popular Course</h4>
                <pre>${JSON.stringify(
                    data,
                    null,
                    2
                )}</pre>
            </div>
        `;

    } catch (error) {

        console.error(error);

    }

}


async function loadCompletionRate() {

    try {

        const response = await fetch(
            `${API}/api/reports/completion-rate`,
            {
                headers: {
                    "Authorization":
                        `Bearer ${getToken()}`
                }
            }
        );


        const data =
            await response.json();


        document.getElementById(
            "reportResult"
        ).innerHTML = `
            <div class="result-card">
                <h4>Completion Rate</h4>
                <pre>${JSON.stringify(
                    data,
                    null,
                    2
                )}</pre>
            </div>
        `;

    } catch (error) {

        console.error(error);

    }

}


/* ========================================
   INSTRUCTOR
======================================== */


function loadInstructorAccess() {

    /*
     * Tests the existing backend endpoint:
     *
     * GET /api/instructor/courses
     */

    fetch(
        `${API}/api/instructor/courses`,
        {
            headers: {
                "Authorization":
                    `Bearer ${getToken()}`
            }
        }
    )
    .then(response => {

        if (!response.ok) {

            throw new Error(
                "Instructor access denied"
            );

        }

        return response.text();

    })
    .then(data => {

        console.log(
            "Instructor endpoint:",
            data
        );

    })
    .catch(error => {

        console.error(error);

    });

}


function showCreateCourse() {

    document.getElementById(
        "createCourseSection"
    ).style.display = "block";

}


async function createCourse() {

    const title =
        document.getElementById(
            "courseTitle"
        ).value;

    const category =
        document.getElementById(
            "courseCategory"
        ).value;

    const level =
        document.getElementById(
            "courseLevel"
        ).value;

    const intro =
        document.getElementById(
            "courseIntro"
        ).value;


    const message =
        document.getElementById(
            "courseMessage"
        );


    try {

        const response = await fetch(
            `${API}/api/v1/courses`,
            {
                method: "POST",

                headers: {
                    "Content-Type":
                        "application/json",

                    "Authorization":
                        `Bearer ${getToken()}`
                },

                /*
                 * These field names must match
                 * CourseCreateRequest.
                 */
                body: JSON.stringify({
                    title: document.getElementById("courseTitle").value,
                    description: document.getElementById("courseIntro").value,
                    category: document.getElementById("courseCategory").value,
                    tags: []
                })
            }
        );


        const data =
            await response.json();


        if (!response.ok) {

            throw new Error(
                data.message ||
                "Course creation failed"
            );

        }


        message.innerText =
            "Course created successfully!";

        message.className =
            "success";


        console.log(
            "Created course:",
            data
        );


    } catch (error) {

        message.innerText =
            error.message;

        message.className =
            "error";

    }

}


/* ========================================
   STUDENT
======================================== */


async function searchCourses() {

    const keywordElement =
        document.getElementById(
            "courseKeyword"
        );


    const keyword =
        keywordElement
            ? keywordElement.value
            : "";


    let url =
        `${API}/api/v1/courses/search?page=0&size=20`;


    if (keyword) {

        url +=
            `&keyword=${encodeURIComponent(
                keyword
            )}`;

    }


    try {

        const response =
            await fetch(url);


        if (!response.ok) {

            throw new Error(
                "Could not load courses"
            );

        }


        const data =
            await response.json();


        displayCourses(
            data.content || []
        );


    } catch (error) {

        document.getElementById(
            "courseResults"
        ).innerHTML = `
            <p class="error">
                ${error.message}
            </p>
        `;

    }

}


function displayCourses(courses) {

    const container =
        document.getElementById(
            "courseResults"
        );


    if (!courses.length) {

        container.innerHTML =
            "<p>No courses found.</p>";

        return;
    }


    container.innerHTML = "";


    courses.forEach(course => {

        const card =
            document.createElement(
                "div"
            );


        card.className =
            "course-card";


        card.innerHTML = `

            <h3>
                ${course.title || "Untitled Course"}
            </h3>

            <p>
                ${course.shortIntro || ""}
            </p>

            <p>
                <strong>Category:</strong>
                ${course.category || "-"}
            </p>

            <p>
                <strong>Level:</strong>
                ${course.level || "-"}
            </p>

            <button
                onclick="enrollCourse(${course.id})">

                Enroll

            </button>

        `;


        container.appendChild(card);

    });

}


async function enrollCourse(courseId) {

    try {

        const response = await fetch(
            `${API}/api/v1/enrollments`,
            {
                method: "POST",

                headers: {
                    "Content-Type":
                        "application/json",

                    "Authorization":
                        `Bearer ${getToken()}`
                },

                body: JSON.stringify({

                    courseId: courseId

                })

            }
        );


        const data =
            await response.json();


        if (!response.ok) {

            throw new Error(
                data.message ||
                "Enrollment failed"
            );

        }


        alert(
            "Successfully enrolled!"
        );


    } catch (error) {

        alert(error.message);

    }

}


/* ========================================
   STUDENT ENROLLMENTS
======================================== */


async function loadMyEnrollments() {

    const user =
        getUser();


    if (!user) {

        return;

    }


    const container =
        document.getElementById(
            "myEnrollments"
        );


    try {

        const response =
            await fetch(
                `${API}/api/v1/enrollments/users/${user.id}`,
                {
                    headers: {
                        "Authorization":
                            `Bearer ${getToken()}`
                    }
                }
            );


        if (!response.ok) {

            throw new Error(
                "Could not load enrollments"
            );

        }


        const data =
            await response.json();


        if (!data.length) {

            container.innerHTML =
                "<p>No enrollments yet.</p>";

            return;

        }


        container.innerHTML =
            data.map(
                enrollment => `

                <div class="result-card">

                    <h4>
                        Course ID:
                        ${enrollment.courseId || "-"}
                    </h4>

                    <p>
                        Status:
                        ${enrollment.status || "-"}
                    </p>

                </div>

            `
            ).join("");


    } catch (error) {

        container.innerHTML = `
            <p class="error">
                ${error.message}
            </p>
        `;

    }

}


/* ========================================
   RECOMMENDATIONS
======================================== */


async function getRecommendations() {

    const input =
        document.getElementById(
            "recommendationSkills"
        );


    const value =
        input.value.trim();


    if (!value) {

        alert(
            "Enter at least one skill."
        );

        return;

    }


    const skills =
        value
            .split(",")
            .map(skill => skill.trim())
            .filter(skill => skill.length > 0);


    try {

        const response =
            await fetch(
                `${API}/api/v1/recommendations`,
                {
                    method: "POST",

                    headers: {
                        "Content-Type":
                            "application/json"
                    },

                    body: JSON.stringify({

                        skills: skills,

                        limit: 5

                    })

                }
            );


        if (!response.ok) {

            throw new Error(
                "Could not get recommendations"
            );

        }


        const data =
            await response.json();


        displayRecommendations(
            data
        );


    } catch (error) {

        document.getElementById(
            "recommendations"
        ).innerHTML = `
            <p class="error">
                ${error.message}
            </p>
        `;

    }

}


function displayRecommendations(
    recommendations
) {

    const container =
        document.getElementById(
            "recommendations"
        );


    if (!recommendations.length) {

        container.innerHTML =
            "<p>No matching courses found.</p>";

        return;

    }


    container.innerHTML =
        recommendations.map(
            course => `

            <div class="course-card">

                <h3>
                    ${course.Title || "Course"}
                </h3>

                <p>
                    ${course["Short Intro"] || ""}
                </p>

                <p>
                    <strong>Category:</strong>
                    ${course.Category || "-"}
                </p>

                <p>
                    <strong>Matched Skills:</strong>
                    ${course.match_count || 0}
                </p>

                <p>
                    <strong>Rating:</strong>
                    ${course.Rating || "-"}
                </p>

            </div>

        `
        ).join("");

}