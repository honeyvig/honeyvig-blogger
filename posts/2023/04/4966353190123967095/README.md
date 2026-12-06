# Form Validation in CodeIgniter with Example

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2023-04-23T07:12:00.000-07:00
- **Last updated:** 2023-04-23T07:12:13.125-07:00
- **Labels:** None
- **Original article:** [https://honeyvig.blogspot.com/2023/04/form-validation-in-codeigniter-with.html](https://honeyvig.blogspot.com/2023/04/form-validation-in-codeigniter-with.html)
- **Blogger post ID:** `4966353190123967095`

---

The Form fields validation is an essential part of any web
application to validate input values before storing into database. The
Form input validated when form submitted.

If you’re working with CodeIgniter framework and created Forms and
wants to add validation to form inputs, then its very easy. CodeIgniter
framework has form validation library `form_validation` to validate various form fields.

So here in this tutorial you will learn how to implement Form Validation in CodeIgniter.

We will cover this tutorial in easy steps with live demo.

 

Before procedding with this tutorial, we hope that you have [setup your CodeIgniter application](https://webdamn.com/codeigniter-tutorial-for-beginners-step-by-step/) with required configuration. So let’s start.

### Step1: Create Controllers File

First we will create controllers `Register.php` in application/controllers directory. The controller will load `Form` helper and `form_validation`. The controllers has function `index()` handle Form validation. We will use `$this->form_validation->set_rules()` function to validate input fields. If form validation `$this->form_validation->run()` is true then post form values otherwise load view page `register`.

```text
<?php if ( ! defined('BASEPATH')) exit('No direct script access allowed');
class Register extends CI_Controller {
	function __construct() {
		parent::__construct();
		$this->load->library('form_validation');
		$this->load->helper('form');
	}
	function index() {
		$this->form_validation->set_rules('name', 'Name', 'trim|required');
		$this->form_validation->set_rules('email', 'Email', 'trim|required|valid_email');
		$this->form_validation->set_rules('password', 'Password', 'trim|required|min_length[5]|matches[cpassword]');
		$this->form_validation->set_rules('cpassword', 'Confrim password', 'trim|required|min_length[5]');
		$this->form_validation->set_rules('website_url', 'Url', 'trim|required');
		if($this->form_validation->run()==true) {
			print_r($this->input->post());
		} else {
			$this->load->view('register');
		}
	}
}
```

### Step2: Create View Page

Now we will create view page `register.php` in `application/views` directory to create HTML Form with input fields and display validation error messages. We will use function `form_open()` and `form_close()` to define start and end form. As we have used Bootstrap design here, so need to include Bootstrap library files in page.

```text
<div class="container">
	<div class="row">
		<h1>Example: Form Validation in CodeIgniter</h1>
		<div class="col-xs-4">
			<?php echo form_open();?>
			<div class="form-group">
				<label for="name">Name:</label>
				<input type="text" name="name" class="form-control" value="<?php echo $this->input->post('name'); ?>" />
				<?php echo form_error('name');  ?>
			</div>
			<div class="form-group">
				<label for="email">Email:</label>
				<input type="text" name="email" class="form-control" value="<?php echo $this->input->post('email'); ?>" />
				<?php echo form_error('email');  ?>
			</div>
			<div class="form-group">
				<label for="password">Password:</label>
				<input type="password" name="password" class="form-control" value="<?php echo $this->input->post('password'); ?>" />
				<?php echo form_error('password');  ?>
			</div>
			<div class="form-group">
				<label for="cpassword">Confirm Password:</label>
				<input type="password" name="cpassword" class="form-control" value="<?php echo $this->input->post('cpassword'); ?>" />
				<?php echo form_error('cpassword');  ?>
			</div>
			<div class="form-group">
				<label for="website">Website:</label>
				<input type="text" name="website_url" class="form-control" value="<?php echo $this->input->post('website_url'); ?>" />
				<?php echo form_error('website_url');  ?>
			</div>
			<div class="form-group"><input class="btn btn-success" type="submit"/> </div>
			<?php echo  form_close();?>
		</div>
	</div>
</div>
```

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
