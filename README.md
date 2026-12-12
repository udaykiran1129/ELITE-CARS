# Car Rental Portal Using PHP and MySQL

## Project Overview
The Car Rental Portal is a web-based application developed to simplify the process of renting vehicles online. Users can view available cars, register, log in, search for vehicles, and make rental bookings. An administrator can manage vehicles, brands, customers, and booking requests through an admin dashboard.

## Technologies Used
- **Frontend:** HTML, CSS, JavaScript, Bootstrap
- **Backend:** PHP
- **Database:** MySQL
- **Server:** Apache
- **Development Environment:** XAMPP

## Features

### User Module
- User registration and login
- Browse available vehicles
- Search and view vehicle details
- Check vehicle availability
- Book rental vehicles
- View booking history
- Manage user profile
- Update password
- Submit testimonials
- Contact the administrator

### Admin Module
- Admin login
- Dashboard management
- Add, edit, and manage vehicles
- Manage vehicle brands
- View registered users
- Manage new bookings
- Confirm or cancel bookings
- Manage customer queries
- Manage testimonials
- Update website information

## Database
The project uses a MySQL database named `carrental`.

Main database tables:
- admin
- tblusers
- tblvehicles
- tblbrands
- tblbooking
- tblpages
- tblcontactusquery
- tblcontactusinfo
- tblsubscribers
- tbltestimonial

## Installation and Setup

1. Install XAMPP on your computer.
2. Download or clone this repository.
3. Extract the project folder.
4. Copy the `carrental` folder into the `htdocs` directory.
5. Start Apache and MySQL from XAMPP.
6. Open phpMyAdmin.
7. Create a database named `carrental`.
8. Import `carrental.sql` from the SQL File folder.
9. Configure the database connection in the project's configuration file.
10. Open your browser and visit:

   `http://localhost/carrental`

## Admin Panel

Access the admin dashboard at:

`http://localhost/carrental/admin`

Configure your own administrator credentials before deployment.

## Project Purpose
This project demonstrates practical web development concepts, including PHP programming, MySQL database connectivity, CRUD operations, user authentication, and online booking management.

## Future Enhancements
- Online payment gateway integration
- GPS-based vehicle tracking
- Mobile responsive improvements
- Email and SMS booking notifications
- Advanced vehicle filtering

## Author
Developed as a Web Development Project.

## License
Check the original project's license and obtain permission before redistributing or modifying third-party source code.
