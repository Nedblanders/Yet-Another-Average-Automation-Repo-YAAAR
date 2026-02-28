# SNMP MIB module (CISCO-VIRTUAL-NIC-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VIRTUAL-NIC-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:11:40 2026
# On host DESKTOP-8D68KPO platform Windows version 11 by user carso
# Using Python version 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)]

if 'mibBuilder' not in globals():
    import sys

    sys.stderr.write(__doc__)
    sys.exit(1)

# Import base ASN.1 objects even if this MIB does not use it

(Integer,
 OctetString,
 ObjectIdentifier) = mibBuilder.importSymbols(
    "ASN1",
    "Integer",
    "OctetString",
    "ObjectIdentifier")

(NamedValues,) = mibBuilder.importSymbols(
    "ASN1-ENUMERATION",
    "NamedValues")
(ConstraintsIntersection,
 ConstraintsUnion,
 SingleValueConstraint,
 ValueRangeConstraint,
 ValueSizeConstraint) = mibBuilder.importSymbols(
    "ASN1-REFINEMENT",
    "ConstraintsIntersection",
    "ConstraintsUnion",
    "SingleValueConstraint",
    "ValueRangeConstraint",
    "ValueSizeConstraint")

# Import SMI symbols from the MIBs this MIB depends on

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(InterfaceIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex")

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

(ModuleCompliance,
 NotificationGroup,
 ObjectGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup",
    "ObjectGroup")

(Bits,
 Counter32,
 Counter64,
 Gauge32,
 Integer32,
 IpAddress,
 ModuleIdentity,
 MibIdentifier,
 NotificationType,
 ObjectIdentity,
 MibScalar,
 MibTable,
 MibTableRow,
 MibTableColumn,
 TimeTicks,
 Unsigned32,
 iso) = mibBuilder.importSymbols(
    "SNMPv2-SMI",
    "Bits",
    "Counter32",
    "Counter64",
    "Gauge32",
    "Integer32",
    "IpAddress",
    "ModuleIdentity",
    "MibIdentifier",
    "NotificationType",
    "ObjectIdentity",
    "MibScalar",
    "MibTable",
    "MibTableRow",
    "MibTableColumn",
    "TimeTicks",
    "Unsigned32",
    "iso")

(DisplayString,
 MacAddress,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoVirtualNicMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 710)
)
if mibBuilder.loadTexts:
    ciscoVirtualNicMIB.setRevisions(
        ("2009-10-26 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoVirtualNicMIB.setLastUpdated("200910260000Z")
if mibBuilder.loadTexts:
    ciscoVirtualNicMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVirtualNicMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoVirtualNicMIB.setDescription("This MIB module defines MIB objects which provide mechanisms to manage the parameters used by or related to Virtual NIC. Virtual switch extends across one or more virtualization servers which host the VM instances. Each virtualization server is represented as a line card module and is assigned to a unique slot in the virtual chassis. All the ports on the virtual switch which can be hooked up to VM VNICs or to special hypervisor ports (e.g. vmk or vswif ports) are represented as virtual ethernet interfaces. Virtual ethernet interfaces(veths) represent the switching ports on the virtual switch which provide networking connectivity to virtual packet based interfaces such as the Virtual NIC (VNIC) interfaces defined on a Virtual Machine (VM). These interfaces are configurable and provide operational information to the network administrator. The assignment of virtual ethernet interface ports to a VM does not change when the VM is migrated. Glossary: APC - Asymmetric Port Channel DVS - Distributed Virtual switch NIC - Network Interface Card NIV - Network interface virtualization PCI - Peripheral Component Interconnect VEM - Virtual Ethernet Module VNIC - Virtual Network Interface Card VSM - Virtual Supervisor Module VM - Virtual Machine VMK - Virtual Machine Kernel VMKNIC - Virtual Machine Kernel Network Interface Card VSWIF - a virtual management port on hosts running VMware ESX. UUID - Universally Unique identifier connectee - Entity connected to a system using veth. eg: Virtual machine System Diagram : ************** * VSM * ************** ' ' ' ' ' ' ' ' ******** ******** * VEM * * VEM * ******** ******** ' ' ' ' ' ' ****** ****** ****** * VM * * VM * * VM * ****** ****** ******")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoVirtualNicMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoVirtualNicMIBNotifs = _CiscoVirtualNicMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 710, 0)
)
_CiscoVirtualNicMIBObjects_ObjectIdentity = ObjectIdentity
ciscoVirtualNicMIBObjects = _CiscoVirtualNicMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 710, 1)
)
_CvnInterfaceObjects_ObjectIdentity = ObjectIdentity
cvnInterfaceObjects = _CvnInterfaceObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 710, 1, 1)
)
_CvnVethIfTable_Object = MibTable
cvnVethIfTable = _CvnVethIfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 710, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cvnVethIfTable.setStatus("current")
if mibBuilder.loadTexts:
    cvnVethIfTable.setDescription("A list of virtual ethernet interfaces managed by VSM.")
_CvnVethIfEntry_Object = MibTableRow
cvnVethIfEntry = _CvnVethIfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 710, 1, 1, 1, 1)
)
cvnVethIfEntry.setIndexNames(
    (0, "CISCO-VIRTUAL-NIC-MIB", "cvnVethInterface"),
)
if mibBuilder.loadTexts:
    cvnVethIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvnVethIfEntry.setDescription("An entry containing management information for a particular virtual ethernet interface. Entries are created by the system when virtual Ethernet interfaces are registered to VSM. Entries are removed when virtual Ethernet interfaces are removed from VSM.")
_CvnVethInterface_Type = InterfaceIndex
_CvnVethInterface_Object = MibTableColumn
cvnVethInterface = _CvnVethInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 710, 1, 1, 1, 1, 1),
    _CvnVethInterface_Type()
)
cvnVethInterface.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvnVethInterface.setStatus("current")
if mibBuilder.loadTexts:
    cvnVethInterface.setDescription("The value of ifIndex for the virtual ethernet interface.")
_CvnVethAdapter_Type = SnmpAdminString
_CvnVethAdapter_Object = MibTableColumn
cvnVethAdapter = _CvnVethAdapter_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 710, 1, 1, 1, 1, 2),
    _CvnVethAdapter_Type()
)
cvnVethAdapter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvnVethAdapter.setStatus("current")
if mibBuilder.loadTexts:
    cvnVethAdapter.setDescription("This object indicates the network adapter used by virtual ethernet interface port. This object contains the Network Adapter ID if Virtual Machine is attached to VNIC. This object contains VMK ID if the Virtual Machine is attached to VMKNIC. This object contains value of 'vswif' if the Virtual Machine is attached to VSWIF.")
_CvnVethOwner_Type = SnmpAdminString
_CvnVethOwner_Object = MibTableColumn
cvnVethOwner = _CvnVethOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 710, 1, 1, 1, 1, 3),
    _CvnVethOwner_Type()
)
cvnVethOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvnVethOwner.setStatus("current")
if mibBuilder.loadTexts:
    cvnVethOwner.setDescription("The name of the Virtual Machine that owns this virtual ethernet interface. When a Virtual Machine attaches to one of the port in physical server via this virtual ethernet interface, this VM will be considered as the owner of this virtual ethernet interface. When Virtual Machine moves from one host to another, its virtual ethernet interface remains unchanged.")
_CvnVethHostID_Type = Unsigned32
_CvnVethHostID_Object = MibTableColumn
cvnVethHostID = _CvnVethHostID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 710, 1, 1, 1, 1, 4),
    _CvnVethHostID_Type()
)
cvnVethHostID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvnVethHostID.setStatus("current")
if mibBuilder.loadTexts:
    cvnVethHostID.setDescription("A unique identifier, assigned by the system, of the registered VEM. A VEM is registered and host a virtual ethernet interface when a Virtual Machine attaches to such VEM by using virtual ethernet interface. A unique identifier, logical module number, is assigned for every VEM. This object contains value of zero if VEM is directly attached to the switch.")
_CvnVethHostAddrType_Type = InetAddressType
_CvnVethHostAddrType_Object = MibTableColumn
cvnVethHostAddrType = _CvnVethHostAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 710, 1, 1, 1, 1, 5),
    _CvnVethHostAddrType_Type()
)
cvnVethHostAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvnVethHostAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cvnVethHostAddrType.setDescription("The type of Internet address of the VEM which hosts the VM.")
_CvnVethHostAddr_Type = InetAddress
_CvnVethHostAddr_Object = MibTableColumn
cvnVethHostAddr = _CvnVethHostAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 710, 1, 1, 1, 1, 6),
    _CvnVethHostAddr_Type()
)
cvnVethHostAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvnVethHostAddr.setStatus("current")
if mibBuilder.loadTexts:
    cvnVethHostAddr.setDescription("The Internet address of the VEM which hosts the VM. The type of this address is determined by the value of the cvnVethHostAddrType object. This object also indicates the management address of the VEM. Value of this object may be changed when virtual ethernet interface moves from one VEM to another VEM.")
_CvnVethPortProfileUsed_Type = SnmpAdminString
_CvnVethPortProfileUsed_Object = MibTableColumn
cvnVethPortProfileUsed = _CvnVethPortProfileUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 710, 1, 1, 1, 1, 7),
    _CvnVethPortProfileUsed_Type()
)
cvnVethPortProfileUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvnVethPortProfileUsed.setStatus("current")
if mibBuilder.loadTexts:
    cvnVethPortProfileUsed.setDescription("The name of port profile which has been applied to the current virtual ethernet interface. Port Profile contains a set of configuration parameters. For example, switchport mode, channel group no., channel group mode, security policy. Port profile is assigned during the registration of virtual ethernet interface.")
_CvnVethIfProfileAlias_Type = SnmpAdminString
_CvnVethIfProfileAlias_Object = MibTableColumn
cvnVethIfProfileAlias = _CvnVethIfProfileAlias_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 710, 1, 1, 1, 1, 8),
    _CvnVethIfProfileAlias_Type()
)
cvnVethIfProfileAlias.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvnVethIfProfileAlias.setStatus("current")
if mibBuilder.loadTexts:
    cvnVethIfProfileAlias.setDescription("The profile alias as seen in external virtualization server for the profile used by this virtual ethernet interface.")


class _CvnVethIfAdditionalState_Type(Integer32):
    """Custom type cvnVethIfAdditionalState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("participating", 2),
          ("suspended", 3),
          ("errDisabled", 4),
          ("nonParticipating", 5))
    )


_CvnVethIfAdditionalState_Type.__name__ = "Integer32"
_CvnVethIfAdditionalState_Object = MibTableColumn
cvnVethIfAdditionalState = _CvnVethIfAdditionalState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 710, 1, 1, 1, 1, 9),
    _CvnVethIfAdditionalState_Type()
)
cvnVethIfAdditionalState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvnVethIfAdditionalState.setStatus("current")
if mibBuilder.loadTexts:
    cvnVethIfAdditionalState.setDescription("This object indicates the additional state of the virtual ethernet interface. none - no additional state. participating - interface is up and participating. Virtual machine is currently connected to system using this interface. suspended - interface is down and has been suspended. errDisabled - interface is down due to error disabled. nonParticipating - interface is up but not participating.")
_CvnVethStateReason_Type = SnmpAdminString
_CvnVethStateReason_Object = MibTableColumn
cvnVethStateReason = _CvnVethStateReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 710, 1, 1, 1, 1, 10),
    _CvnVethStateReason_Type()
)
cvnVethStateReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvnVethStateReason.setStatus("current")
if mibBuilder.loadTexts:
    cvnVethStateReason.setDescription("This object indicates the reason for the additional state specified in cvnVethIfAdditionalState.")
_CvnPinningTable_Object = MibTable
cvnPinningTable = _CvnPinningTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 710, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cvnPinningTable.setStatus("current")
if mibBuilder.loadTexts:
    cvnPinningTable.setDescription("A list of virtual ethernet interfaces which supports pinning functionality in VSM. Pinning is a mechanism of directing traffic to or from a interface through a particular interface in a switch. By default, system use load balancing algorithm to pick the best possible physical interface automatically. However, user may use pinning functionality to instrument the finite control on the traffic flow between virtual ethernet interfaces and actual physical interfaces in VSM. For example, user may want to configure that packets from a particular virtual ethernet interface always go out through first interface in the port channel irrespective of load balancing policy on the switch. In order to achieve this, user can pin the virtual ethernet interface to first interface of the switch.")
_CvnPinningEntry_Object = MibTableRow
cvnPinningEntry = _CvnPinningEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 710, 1, 1, 2, 1)
)
cvnPinningEntry.setIndexNames(
    (0, "CISCO-VIRTUAL-NIC-MIB", "cvnVethInterface"),
)
if mibBuilder.loadTexts:
    cvnPinningEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvnPinningEntry.setDescription("An entry containing pinning management information for a particular virtual ethernet interface. Entry is created by the system when a virtual Ethernet interface with pinning functionality is registered to VSM. Entry is removed when a virtual Ethernet interface with pinning functionality is removed from VSM.")


class _CvnPinnedSubGrpId_Type(Integer32):
    """Custom type cvnPinnedSubGrpId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 2147483647),
    )


_CvnPinnedSubGrpId_Type.__name__ = "Integer32"
_CvnPinnedSubGrpId_Object = MibTableColumn
cvnPinnedSubGrpId = _CvnPinnedSubGrpId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 710, 1, 1, 2, 1, 1),
    _CvnPinnedSubGrpId_Type()
)
cvnPinnedSubGrpId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvnPinnedSubGrpId.setStatus("current")
if mibBuilder.loadTexts:
    cvnPinnedSubGrpId.setDescription("This object indicates the sub-group ID to which virtual ethernet interface is pinned. This object returns negative vlaue (-1) if subgroup id is not assigned.")
_CvnConnecteeObjects_ObjectIdentity = ObjectIdentity
cvnConnecteeObjects = _CvnConnecteeObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 710, 1, 2)
)
_CvnConnecteeTable_Object = MibTable
cvnConnecteeTable = _CvnConnecteeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 710, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cvnConnecteeTable.setStatus("current")
if mibBuilder.loadTexts:
    cvnConnecteeTable.setDescription("A list of connectees which are currently attached to virtual ethernet interfaces. Virtual machine connects to a physical entity using a virtual ethernet interface. In this scenario the Virtual Machine is called connectee, physical entity is called host. Whenever a Virtual Machine is connected using virtual ethernet interface we have mapping between physical and virtual interfaces. This object gives the mapping of all virtual ehternet interfaces to their corresponding physical entities.")
_CvnConnecteeEntry_Object = MibTableRow
cvnConnecteeEntry = _CvnConnecteeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 710, 1, 2, 1, 1)
)
cvnConnecteeEntry.setIndexNames(
    (0, "CISCO-VIRTUAL-NIC-MIB", "cvnVethInterface"),
)
if mibBuilder.loadTexts:
    cvnConnecteeEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvnConnecteeEntry.setDescription("An entry containing management information for a particular connectee. Entry is created when a connectee connects to VSM. Entry is deleted when a connectee has been disconnected.")


class _CvnConnecteeAttachType_Type(Integer32):
    """Custom type cvnConnecteeAttachType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("vem", 2),
          ("niv", 3))
    )


_CvnConnecteeAttachType_Type.__name__ = "Integer32"
_CvnConnecteeAttachType_Object = MibTableColumn
cvnConnecteeAttachType = _CvnConnecteeAttachType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 710, 1, 2, 1, 1, 1),
    _CvnConnecteeAttachType_Type()
)
cvnConnecteeAttachType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvnConnecteeAttachType.setStatus("current")
if mibBuilder.loadTexts:
    cvnConnecteeAttachType.setDescription("This object indicates how virtual ethernet interface is attached to this system. none - virtual ethernet interface is not participating. vem - Always a dynamic attachment. For this type of attachment switching is done by host at software layer. niv - A fixed or dynamic attachment. For this type of attachment switching is done in asics")
_CvnDVSPort_Type = Unsigned32
_CvnDVSPort_Object = MibTableColumn
cvnDVSPort = _CvnDVSPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 710, 1, 2, 1, 1, 2),
    _CvnDVSPort_Type()
)
cvnDVSPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvnDVSPort.setStatus("current")
if mibBuilder.loadTexts:
    cvnDVSPort.setDescription("This object indicates the port of DVS to which virtual ethernet interface is attached.")
_CvnConnecteeName_Type = SnmpAdminString
_CvnConnecteeName_Object = MibTableColumn
cvnConnecteeName = _CvnConnecteeName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 710, 1, 2, 1, 1, 3),
    _CvnConnecteeName_Type()
)
cvnConnecteeName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvnConnecteeName.setStatus("current")
if mibBuilder.loadTexts:
    cvnConnecteeName.setDescription("This object indicates the name of the connectee attached to virtual ethernet interface. For example it will return name of virtual machine or host connected to the system")
_CvnConnecteeUuid_Type = SnmpAdminString
_CvnConnecteeUuid_Object = MibTableColumn
cvnConnecteeUuid = _CvnConnecteeUuid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 710, 1, 2, 1, 1, 4),
    _CvnConnecteeUuid_Type()
)
cvnConnecteeUuid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvnConnecteeUuid.setStatus("current")
if mibBuilder.loadTexts:
    cvnConnecteeUuid.setDescription("This object indicates the UUID of the connectee attached to this virtual ethernet interface.")


class _CvnConnecteeType_Type(Integer32):
    """Custom type cvnConnecteeType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("vmwareVm", 2),
          ("vmwareHost", 3))
    )


_CvnConnecteeType_Type.__name__ = "Integer32"
_CvnConnecteeType_Object = MibTableColumn
cvnConnecteeType = _CvnConnecteeType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 710, 1, 2, 1, 1, 5),
    _CvnConnecteeType_Type()
)
cvnConnecteeType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvnConnecteeType.setStatus("current")
if mibBuilder.loadTexts:
    cvnConnecteeType.setDescription("This object indicates the type of connectee attached to this virtual ethernet interface. Connectee type can be host, Virtual Machine from different vendors etc. unknown - The type of connectee is unknown. vmwareVm - Connectee is a Virtual Machine vmwareHost - Connectee is a host")
_CvnConnecteeMac_Type = MacAddress
_CvnConnecteeMac_Object = MibTableColumn
cvnConnecteeMac = _CvnConnecteeMac_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 710, 1, 2, 1, 1, 6),
    _CvnConnecteeMac_Type()
)
cvnConnecteeMac.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvnConnecteeMac.setStatus("current")
if mibBuilder.loadTexts:
    cvnConnecteeMac.setDescription("This object indicates the MAC address of the connectee.")
_CvnConnecteeDeviceName_Type = SnmpAdminString
_CvnConnecteeDeviceName_Object = MibTableColumn
cvnConnecteeDeviceName = _CvnConnecteeDeviceName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 710, 1, 2, 1, 1, 7),
    _CvnConnecteeDeviceName_Type()
)
cvnConnecteeDeviceName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvnConnecteeDeviceName.setStatus("current")
if mibBuilder.loadTexts:
    cvnConnecteeDeviceName.setDescription("This object indicates the device ID or port ID of the connectee to which virtual ethernet interface is attached to.")


class _CvnConnecteeDeviceType_Type(Integer32):
    """Custom type cvnConnecteeDeviceType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("pnic", 2),
          ("vnic", 3),
          ("vswif", 4),
          ("vmknic", 5))
    )


_CvnConnecteeDeviceType_Type.__name__ = "Integer32"
_CvnConnecteeDeviceType_Object = MibTableColumn
cvnConnecteeDeviceType = _CvnConnecteeDeviceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 710, 1, 2, 1, 1, 8),
    _CvnConnecteeDeviceType_Type()
)
cvnConnecteeDeviceType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvnConnecteeDeviceType.setStatus("current")
if mibBuilder.loadTexts:
    cvnConnecteeDeviceType.setDescription("This object indicates the type of connectee device attached to this virtual ethernet interface. Connectee Device type can be VMKNIC, VSWIF,VNIC etc. unknown - The device type is none of followings. pnic - Physical NIC vnic - Virtual NIC vswif - Virtual Switch Interface vmknic - Virtual machine kernel NIC")
_CiscoVirtualNicMIBConformance_ObjectIdentity = ObjectIdentity
ciscoVirtualNicMIBConformance = _CiscoVirtualNicMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 710, 2)
)
_CiscoVirtualNicMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoVirtualNicMIBCompliances = _CiscoVirtualNicMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 710, 2, 1)
)
_CiscoVirtualNicMIBGroups_ObjectIdentity = ObjectIdentity
ciscoVirtualNicMIBGroups = _CiscoVirtualNicMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 710, 2, 2)
)

# Managed Objects groups

cvnVethGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 710, 2, 2, 1)
)
cvnVethGroup.setObjects(
      *(("CISCO-VIRTUAL-NIC-MIB", "cvnVethAdapter"),
        ("CISCO-VIRTUAL-NIC-MIB", "cvnVethOwner"),
        ("CISCO-VIRTUAL-NIC-MIB", "cvnVethHostID"),
        ("CISCO-VIRTUAL-NIC-MIB", "cvnVethHostAddrType"),
        ("CISCO-VIRTUAL-NIC-MIB", "cvnVethHostAddr"),
        ("CISCO-VIRTUAL-NIC-MIB", "cvnVethPortProfileUsed"),
        ("CISCO-VIRTUAL-NIC-MIB", "cvnVethIfProfileAlias"),
        ("CISCO-VIRTUAL-NIC-MIB", "cvnVethIfAdditionalState"),
        ("CISCO-VIRTUAL-NIC-MIB", "cvnVethStateReason"))
)
if mibBuilder.loadTexts:
    cvnVethGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvnVethGroup.setDescription("A collection of objects providing the virtual ethernet interface management information on the device.")

cvnPinningGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 710, 2, 2, 2)
)
cvnPinningGroup.setObjects(
    ("CISCO-VIRTUAL-NIC-MIB", "cvnPinnedSubGrpId")
)
if mibBuilder.loadTexts:
    cvnPinningGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvnPinningGroup.setDescription("A collection of objects providing management information of pinning functionality.")

cvnConnecteeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 710, 2, 2, 3)
)
cvnConnecteeGroup.setObjects(
      *(("CISCO-VIRTUAL-NIC-MIB", "cvnConnecteeAttachType"),
        ("CISCO-VIRTUAL-NIC-MIB", "cvnDVSPort"),
        ("CISCO-VIRTUAL-NIC-MIB", "cvnConnecteeName"),
        ("CISCO-VIRTUAL-NIC-MIB", "cvnConnecteeUuid"),
        ("CISCO-VIRTUAL-NIC-MIB", "cvnConnecteeType"),
        ("CISCO-VIRTUAL-NIC-MIB", "cvnConnecteeMac"),
        ("CISCO-VIRTUAL-NIC-MIB", "cvnConnecteeDeviceName"),
        ("CISCO-VIRTUAL-NIC-MIB", "cvnConnecteeDeviceType"))
)
if mibBuilder.loadTexts:
    cvnConnecteeGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvnConnecteeGroup.setDescription("A collection of objects providing management information of connectee.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

virtualNicMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 710, 2, 1, 1)
)
virtualNicMIBCompliance.setObjects(
      *(("CISCO-VIRTUAL-NIC-MIB", "cvnVethGroup"),
        ("CISCO-VIRTUAL-NIC-MIB", "cvnPinningGroup"),
        ("CISCO-VIRTUAL-NIC-MIB", "cvnConnecteeGroup"))
)
if mibBuilder.loadTexts:
    virtualNicMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    virtualNicMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO-VIRTUAL-NIC-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VIRTUAL-NIC-MIB",
    **{"ciscoVirtualNicMIB": ciscoVirtualNicMIB,
       "ciscoVirtualNicMIBNotifs": ciscoVirtualNicMIBNotifs,
       "ciscoVirtualNicMIBObjects": ciscoVirtualNicMIBObjects,
       "cvnInterfaceObjects": cvnInterfaceObjects,
       "cvnVethIfTable": cvnVethIfTable,
       "cvnVethIfEntry": cvnVethIfEntry,
       "cvnVethInterface": cvnVethInterface,
       "cvnVethAdapter": cvnVethAdapter,
       "cvnVethOwner": cvnVethOwner,
       "cvnVethHostID": cvnVethHostID,
       "cvnVethHostAddrType": cvnVethHostAddrType,
       "cvnVethHostAddr": cvnVethHostAddr,
       "cvnVethPortProfileUsed": cvnVethPortProfileUsed,
       "cvnVethIfProfileAlias": cvnVethIfProfileAlias,
       "cvnVethIfAdditionalState": cvnVethIfAdditionalState,
       "cvnVethStateReason": cvnVethStateReason,
       "cvnPinningTable": cvnPinningTable,
       "cvnPinningEntry": cvnPinningEntry,
       "cvnPinnedSubGrpId": cvnPinnedSubGrpId,
       "cvnConnecteeObjects": cvnConnecteeObjects,
       "cvnConnecteeTable": cvnConnecteeTable,
       "cvnConnecteeEntry": cvnConnecteeEntry,
       "cvnConnecteeAttachType": cvnConnecteeAttachType,
       "cvnDVSPort": cvnDVSPort,
       "cvnConnecteeName": cvnConnecteeName,
       "cvnConnecteeUuid": cvnConnecteeUuid,
       "cvnConnecteeType": cvnConnecteeType,
       "cvnConnecteeMac": cvnConnecteeMac,
       "cvnConnecteeDeviceName": cvnConnecteeDeviceName,
       "cvnConnecteeDeviceType": cvnConnecteeDeviceType,
       "ciscoVirtualNicMIBConformance": ciscoVirtualNicMIBConformance,
       "ciscoVirtualNicMIBCompliances": ciscoVirtualNicMIBCompliances,
       "virtualNicMIBCompliance": virtualNicMIBCompliance,
       "ciscoVirtualNicMIBGroups": ciscoVirtualNicMIBGroups,
       "cvnVethGroup": cvnVethGroup,
       "cvnPinningGroup": cvnPinningGroup,
       "cvnConnecteeGroup": cvnConnecteeGroup}
)
