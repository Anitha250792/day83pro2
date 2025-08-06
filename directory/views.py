# directory/views.py

from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .models import Employee, Department

class EmployeeListView(ListView):
    model = Employee
    template_name = 'directory/employee_list.html'
    context_object_name = 'employees'

    def get_queryset(self):
        dept = self.request.GET.get('dept')
        if dept:
            return Employee.objects.filter(department__name=dept)
        return Employee.objects.all()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['departments'] = Department.objects.all()
        return context

class EmployeeDetailView(DetailView):
    model = Employee
    template_name = 'directory/employee_detail.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['breadcrumbs'] = [
            {'name': 'Home', 'url': '/'},
            {'name': self.object.name}
        ]
        return context

class EmployeeCreateView(LoginRequiredMixin, CreateView):
    model = Employee
    fields = ['name', 'department', 'email', 'phone', 'position']
    template_name = 'directory/employee_form.html'

class EmployeeUpdateView(LoginRequiredMixin, UpdateView):
    model = Employee
    fields = ['name', 'department', 'email', 'phone', 'position']
    template_name = 'directory/employee_form.html'

class EmployeeDeleteView(LoginRequiredMixin, DeleteView):
    model = Employee
    success_url = reverse_lazy('employee-list')
    template_name = 'directory/employee_confirm_delete.html'
