# SNMP MIB module (CISCO-DSL-PROVISION-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-DSL-PROVISION-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:13:47 2026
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

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

(InterfaceIndexOrZero,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndexOrZero",
    "ifIndex")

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
 PhysAddress,
 RowStatus,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoDslProvisionMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 30)
)
if mibBuilder.loadTexts:
    ciscoDslProvisionMIB.setRevisions(
        ("2005-12-14 00:00",
         "1999-06-18 00:00")
    )
if mibBuilder.loadTexts:
    ciscoDslProvisionMIB.setLastUpdated("200512140000Z")
if mibBuilder.loadTexts:
    ciscoDslProvisionMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoDslProvisionMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-dsl@cisco.com")
if mibBuilder.loadTexts:
    ciscoDslProvisionMIB.setDescription("Cisco DSL (Digital Subscriber Line) Provision MIB Module. It is used to create subscriber PPP over ATM sessions and related tasks.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoDslProvMIBObjects_ObjectIdentity = ObjectIdentity
ciscoDslProvMIBObjects = _CiscoDslProvMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1)
)
_CdslNrpSlot_ObjectIdentity = ObjectIdentity
cdslNrpSlot = _CdslNrpSlot_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 1)
)


class _CdslMaxNrps_Type(Unsigned32):
    """Custom type cdslMaxNrps based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CdslMaxNrps_Type.__name__ = "Unsigned32"
_CdslMaxNrps_Object = MibScalar
cdslMaxNrps = _CdslMaxNrps_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 1, 1),
    _CdslMaxNrps_Type()
)
cdslMaxNrps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdslMaxNrps.setStatus("current")
if mibBuilder.loadTexts:
    cdslMaxNrps.setDescription("Maximum number of the node routing processors (NRP) allowed in the system.")


class _CdslNrpNumber_Type(Gauge32):
    """Custom type cdslNrpNumber based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CdslNrpNumber_Type.__name__ = "Gauge32"
_CdslNrpNumber_Object = MibScalar
cdslNrpNumber = _CdslNrpNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 1, 2),
    _CdslNrpNumber_Type()
)
cdslNrpNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdslNrpNumber.setStatus("current")
if mibBuilder.loadTexts:
    cdslNrpNumber.setDescription("The number of NRPs that are present in this system.")
_CdslNrpIpAddressTable_Object = MibTable
cdslNrpIpAddressTable = _CdslNrpIpAddressTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cdslNrpIpAddressTable.setStatus("current")
if mibBuilder.loadTexts:
    cdslNrpIpAddressTable.setDescription("This table reflects the IP addresses of each NRP in the system.")
_CdslNrpIpAddressEntry_Object = MibTableRow
cdslNrpIpAddressEntry = _CdslNrpIpAddressEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 1, 3, 1)
)
cdslNrpIpAddressEntry.setIndexNames(
    (0, "CISCO-DSL-PROVISION-MIB", "cdslNrpSlotIndex"),
)
if mibBuilder.loadTexts:
    cdslNrpIpAddressEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdslNrpIpAddressEntry.setDescription("These entries are used to store the IP Addresses of NRP cards that are inserted in the indexed slot. The IP addresses are used to access these cards.")


class _CdslNrpSlotIndex_Type(Integer32):
    """Custom type cdslNrpSlotIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CdslNrpSlotIndex_Type.__name__ = "Integer32"
_CdslNrpSlotIndex_Object = MibTableColumn
cdslNrpSlotIndex = _CdslNrpSlotIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 1, 3, 1, 1),
    _CdslNrpSlotIndex_Type()
)
cdslNrpSlotIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdslNrpSlotIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdslNrpSlotIndex.setDescription("The object specifies the identifier of a slot containing a NRP.")
_CdslNrpIpAddress_Type = IpAddress
_CdslNrpIpAddress_Object = MibTableColumn
cdslNrpIpAddress = _CdslNrpIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 1, 3, 1, 2),
    _CdslNrpIpAddress_Type()
)
cdslNrpIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdslNrpIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    cdslNrpIpAddress.setDescription("The object specifies the IP addresses associated with the NRP contained in the slot identified by cdslNrpSlotIndex.")
_CdslVirtualTemplate_ObjectIdentity = ObjectIdentity
cdslVirtualTemplate = _CdslVirtualTemplate_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 2)
)
_CdslVirtualTemplateNumberTable_Object = MibTable
cdslVirtualTemplateNumberTable = _CdslVirtualTemplateNumberTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cdslVirtualTemplateNumberTable.setStatus("current")
if mibBuilder.loadTexts:
    cdslVirtualTemplateNumberTable.setDescription("This table reflects the number of virtual template that are presently set up in each NRP. A virtual template interface is a logical entity a configuration for a serial-interface but not tied to a physical interface - thatcan be applied dynamically as needed.")
_CdslVirtualTemplateNumberEntry_Object = MibTableRow
cdslVirtualTemplateNumberEntry = _CdslVirtualTemplateNumberEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 2, 1, 1)
)
cdslVirtualTemplateNumberEntry.setIndexNames(
    (0, "CISCO-DSL-PROVISION-MIB", "cdslNrpSlotIndex"),
)
if mibBuilder.loadTexts:
    cdslVirtualTemplateNumberEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdslVirtualTemplateNumberEntry.setDescription("Entries are read only.")


class _CdslMaxVirtualTemplates_Type(Unsigned32):
    """Custom type cdslMaxVirtualTemplates based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CdslMaxVirtualTemplates_Type.__name__ = "Unsigned32"
_CdslMaxVirtualTemplates_Object = MibTableColumn
cdslMaxVirtualTemplates = _CdslMaxVirtualTemplates_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 2, 1, 1, 1),
    _CdslMaxVirtualTemplates_Type()
)
cdslMaxVirtualTemplates.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdslMaxVirtualTemplates.setStatus("current")
if mibBuilder.loadTexts:
    cdslMaxVirtualTemplates.setDescription("The object specifies the maximum number of virtual templates allowed in one single NRP.")


class _CdslVirtualTemplates_Type(Gauge32):
    """Custom type cdslVirtualTemplates based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CdslVirtualTemplates_Type.__name__ = "Gauge32"
_CdslVirtualTemplates_Object = MibTableColumn
cdslVirtualTemplates = _CdslVirtualTemplates_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 2, 1, 1, 2),
    _CdslVirtualTemplates_Type()
)
cdslVirtualTemplates.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdslVirtualTemplates.setStatus("current")
if mibBuilder.loadTexts:
    cdslVirtualTemplates.setDescription("This object indicates the number of virtual templates presently set up in each NRP identified by cdslNrpSlotIndex.")
_CdslVirtualTemplateTable_Object = MibTable
cdslVirtualTemplateTable = _CdslVirtualTemplateTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cdslVirtualTemplateTable.setStatus("current")
if mibBuilder.loadTexts:
    cdslVirtualTemplateTable.setDescription("This table includes the virtual templates in the NRP identified by cNrpSlotIndex. Though a virtual template is often called a virtual template interface, it is not reflected in the ifTable.")
_CdslVirtualTemplateEntry_Object = MibTableRow
cdslVirtualTemplateEntry = _CdslVirtualTemplateEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 2, 2, 1)
)
cdslVirtualTemplateEntry.setIndexNames(
    (0, "CISCO-DSL-PROVISION-MIB", "cdslNrpSlotIndex"),
    (0, "CISCO-DSL-PROVISION-MIB", "cdslVTIndex"),
)
if mibBuilder.loadTexts:
    cdslVirtualTemplateEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdslVirtualTemplateEntry.setDescription("User may create a new entry or delete an existing entry. Entries may be created without explicitly setting cdslVTRowStatus. While the row status is 'active', objects having read-create access can be changed.")


class _CdslVTIndex_Type(Integer32):
    """Custom type cdslVTIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CdslVTIndex_Type.__name__ = "Integer32"
_CdslVTIndex_Object = MibTableColumn
cdslVTIndex = _CdslVTIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 2, 2, 1, 1),
    _CdslVTIndex_Type()
)
cdslVTIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdslVTIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdslVTIndex.setDescription("This object represents an arbitrary index used to identify the virtual template entry.")


class _CdslVTIpAddressMethod_Type(Integer32):
    """Custom type cdslVTIpAddressMethod based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("none", 0),
          ("ipAddress", 1),
          ("interfaceIp", 2),
          ("negotiate", 3))
    )


_CdslVTIpAddressMethod_Type.__name__ = "Integer32"
_CdslVTIpAddressMethod_Object = MibTableColumn
cdslVTIpAddressMethod = _CdslVTIpAddressMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 2, 2, 1, 2),
    _CdslVTIpAddressMethod_Type()
)
cdslVTIpAddressMethod.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVTIpAddressMethod.setStatus("current")
if mibBuilder.loadTexts:
    cdslVTIpAddressMethod.setDescription("This object indicates how an IP address is obtained to be associated with this virtual template. The actual parameters of these methods are indicated by the objects defined after. none -- means no IP address associated. ipAddress -- means an explicit IP address and mask. interfaceIp -- uses the IP address of an interface if it has one. negotiate -- obtains IP address from a pre-configured DHCP server. In the set operation, only the parameter corresponding to this object is considered. All other parameters are ignored and forgotten.")
_CdslVTIpAddress_Type = IpAddress
_CdslVTIpAddress_Object = MibTableColumn
cdslVTIpAddress = _CdslVTIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 2, 2, 1, 3),
    _CdslVTIpAddress_Type()
)
cdslVTIpAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVTIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    cdslVTIpAddress.setDescription("This object specifies the IP address associated with this virtual template entry. This object is only valid when cdslVTIpAddressMethod is 'ipAddress'. To set the value correctly, this object shall be set in the same packet as cdslVTIpAddressMethod.")


class _CdslVTIpAddressMask_Type(IpAddress):
    """Custom type cdslVTIpAddressMask based on IpAddress"""
    defaultHexValue = "ffffffff"


_CdslVTIpAddressMask_Type.__name__ = "IpAddress"
_CdslVTIpAddressMask_Object = MibTableColumn
cdslVTIpAddressMask = _CdslVTIpAddressMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 2, 2, 1, 4),
    _CdslVTIpAddressMask_Type()
)
cdslVTIpAddressMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVTIpAddressMask.setStatus("current")
if mibBuilder.loadTexts:
    cdslVTIpAddressMask.setDescription("This object specifies the IP address mask. This object is only valid when cdslVTIpAddressMethod is 'ipAddress'. To set the value correctly, this object shall be set in the same packet as cdslVTIpAddressMethod.")


class _CdslVTIpIfIndex_Type(InterfaceIndexOrZero):
    """Custom type cdslVTIpIfIndex based on InterfaceIndexOrZero"""
    defaultValue = 0


_CdslVTIpIfIndex_Type.__name__ = "InterfaceIndexOrZero"
_CdslVTIpIfIndex_Object = MibTableColumn
cdslVTIpIfIndex = _CdslVTIpIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 2, 2, 1, 5),
    _CdslVTIpIfIndex_Type()
)
cdslVTIpIfIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVTIpIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdslVTIpIfIndex.setDescription("This object specifies the ifIndex of the interface, whose IP address will be used for the virtual template entry. Any interface with an IP address in the routing processor can be selected. This object is only valid when cdslVTIpAddressMethod is 'interfaceIp'. To set the value correctly, this object shall be set in the same packet as cdslVTIpAddressMethod.")


class _CdslVTPeerIpAddressMethod_Type(Integer32):
    """Custom type cdslVTPeerIpAddressMethod based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("none", 0),
          ("negotiate", 1),
          ("ipAddressPool", 2))
    )


_CdslVTPeerIpAddressMethod_Type.__name__ = "Integer32"
_CdslVTPeerIpAddressMethod_Object = MibTableColumn
cdslVTPeerIpAddressMethod = _CdslVTPeerIpAddressMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 2, 2, 1, 6),
    _CdslVTPeerIpAddressMethod_Type()
)
cdslVTPeerIpAddressMethod.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVTPeerIpAddressMethod.setStatus("current")
if mibBuilder.loadTexts:
    cdslVTPeerIpAddressMethod.setDescription("This object indicates how an IP address is obtained when a peer requesting one. The actual parameters of these methods are indicated by the objects defined after. none -- means no IP address associated. negotiate -- obtains IP address from a pre-configured DHCP server. ipAddressPool -- obtains IP address from an ip address pool specified by cdslVTPeerIpAddrPool to be defined. In the set operation, only the parameter corresponding to the value of this object is considered. All other parameters are ignored and forgotten.")


class _CdslVTPeerIpAddrPool_Type(DisplayString):
    """Custom type cdslVTPeerIpAddrPool based on DisplayString"""
    defaultValue = OctetString("")

    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CdslVTPeerIpAddrPool_Type.__name__ = "DisplayString"
_CdslVTPeerIpAddrPool_Object = MibTableColumn
cdslVTPeerIpAddrPool = _CdslVTPeerIpAddrPool_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 2, 2, 1, 7),
    _CdslVTPeerIpAddrPool_Type()
)
cdslVTPeerIpAddrPool.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVTPeerIpAddrPool.setStatus("current")
if mibBuilder.loadTexts:
    cdslVTPeerIpAddrPool.setDescription("This object is used to specify peer default local IP address pool name. This object is only valid when cdslVTPeerIpAddressMethod is 'ipAddressPool'. To set the value correctly, this object shall be set in the same packet as cdslVTPeerIpAddressMethod. If set this object to a pool name that does not correspond to any entry in the cdslLocalIpAddrPoolTable, then the global IP address mechanism shall be applied. So to use the global IP address mechanism, one should set this object to a non-existent cdslLocalIpAddrPoolName or an empty string.")


class _CdslVTPppAuthChap_Type(Integer32):
    """Custom type cdslVTPppAuthChap based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CdslVTPppAuthChap_Type.__name__ = "Integer32"
_CdslVTPppAuthChap_Object = MibTableColumn
cdslVTPppAuthChap = _CdslVTPppAuthChap_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 2, 2, 1, 8),
    _CdslVTPppAuthChap_Type()
)
cdslVTPppAuthChap.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVTPppAuthChap.setStatus("current")
if mibBuilder.loadTexts:
    cdslVTPppAuthChap.setDescription("This object is used to specify to use Challenge Handshake Authentication Protocol (CHAP) authentication method and the order it is used. The value zero indicates that CHAP is not used. See the description of object cdslVTPppAuthPap for the meaning of non-zero value.")


class _CdslVTPppAuthMSChap_Type(Integer32):
    """Custom type cdslVTPppAuthMSChap based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CdslVTPppAuthMSChap_Type.__name__ = "Integer32"
_CdslVTPppAuthMSChap_Object = MibTableColumn
cdslVTPppAuthMSChap = _CdslVTPppAuthMSChap_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 2, 2, 1, 9),
    _CdslVTPppAuthMSChap_Type()
)
cdslVTPppAuthMSChap.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVTPppAuthMSChap.setStatus("current")
if mibBuilder.loadTexts:
    cdslVTPppAuthMSChap.setDescription("This object is used to specify the use of Microsoft's CHAP (MSCHAP) authentication method and the order it is used. The value zero indicates that MSCHAP is not used. See the description of object cdslVTPppAuthPap for the meaning of non-zero value.")


class _CdslVTPppAuthPap_Type(Integer32):
    """Custom type cdslVTPppAuthPap based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CdslVTPppAuthPap_Type.__name__ = "Integer32"
_CdslVTPppAuthPap_Object = MibTableColumn
cdslVTPppAuthPap = _CdslVTPppAuthPap_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 2, 2, 1, 10),
    _CdslVTPppAuthPap_Type()
)
cdslVTPppAuthPap.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVTPppAuthPap.setStatus("current")
if mibBuilder.loadTexts:
    cdslVTPppAuthPap.setDescription("This object is used to specify whether to use Password Authentication Protocol (PAP) authentication method and the order it is used. This object is one of multiple objects used to specify authentication methods. The other authentication method objects are cdslVTPppAuthChap and cdslVTPppAuthMSChap. A non-zero value for any of these authentication method objects indicates that its associated authentication method is to be employed. The value of these objects indicates the order in which their respective methods should be applied to the process of authenticating users. The lowest non-zero valued authentication method object is used first. If it fails, the second lowest is applied. If all methods fail, the user is rejected. If multiple objects are set to the same value, then the order of the corresponding methods will be adjusted in the order of CHAP, MSCHAP and PAP. Each time one of these auth method value is set, all the auth method object values will be re-assigned to reflect the order change and the values will be in an incremental order started from one. So the return value(s) of a snmpget request for these objects may be different from what they are set. However the order is preserved.")


class _CdslVTPppChapHost_Type(DisplayString):
    """Custom type cdslVTPppChapHost based on DisplayString"""
    defaultValue = OctetString("")

    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CdslVTPppChapHost_Type.__name__ = "DisplayString"
_CdslVTPppChapHost_Object = MibTableColumn
cdslVTPppChapHost = _CdslVTPppChapHost_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 2, 2, 1, 11),
    _CdslVTPppChapHost_Type()
)
cdslVTPppChapHost.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVTPppChapHost.setStatus("current")
if mibBuilder.loadTexts:
    cdslVTPppChapHost.setDescription("This object is used to specify the PPP CHAP host name.")


class _CdslVTPppChapPassword_Type(DisplayString):
    """Custom type cdslVTPppChapPassword based on DisplayString"""
    defaultValue = OctetString("")

    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 25),
    )


_CdslVTPppChapPassword_Type.__name__ = "DisplayString"
_CdslVTPppChapPassword_Object = MibTableColumn
cdslVTPppChapPassword = _CdslVTPppChapPassword_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 2, 2, 1, 12),
    _CdslVTPppChapPassword_Type()
)
cdslVTPppChapPassword.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVTPppChapPassword.setStatus("current")
if mibBuilder.loadTexts:
    cdslVTPppChapPassword.setDescription("This object is used to specify the PPP CHAP password.")


class _CdslVTPppChapEncrypType_Type(TruthValue):
    """Custom type cdslVTPppChapEncrypType based on TruthValue"""
    defaultValue = 2


_CdslVTPppChapEncrypType_Type.__name__ = "TruthValue"
_CdslVTPppChapEncrypType_Object = MibTableColumn
cdslVTPppChapEncrypType = _CdslVTPppChapEncrypType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 2, 2, 1, 13),
    _CdslVTPppChapEncrypType_Type()
)
cdslVTPppChapEncrypType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVTPppChapEncrypType.setStatus("current")
if mibBuilder.loadTexts:
    cdslVTPppChapEncrypType.setDescription("This object is used to specify whether to encrypt the PPP CHAP password. Only effective when cdslVTPppChapPassword is non-empty.")


class _CdslVTPppChapRefuse_Type(Integer32):
    """Custom type cdslVTPppChapRefuse based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("no", 1),
          ("refuse", 2),
          ("refuseCallinOnly", 3))
    )


_CdslVTPppChapRefuse_Type.__name__ = "Integer32"
_CdslVTPppChapRefuse_Object = MibTableColumn
cdslVTPppChapRefuse = _CdslVTPppChapRefuse_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 2, 2, 1, 14),
    _CdslVTPppChapRefuse_Type()
)
cdslVTPppChapRefuse.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVTPppChapRefuse.setStatus("current")
if mibBuilder.loadTexts:
    cdslVTPppChapRefuse.setDescription("The object is used to refuse CHAP authentication from peers requesting it. To disable this function set the value to no. RefuseCallinOnly indicating the system to refuse to answer CHAP authentication challenges received from the peer, but will still require the peer to answer any CHAP challenges this system sends. ")


class _CdslVTPppChapWaitPeer_Type(TruthValue):
    """Custom type cdslVTPppChapWaitPeer based on TruthValue"""
    defaultValue = 1


_CdslVTPppChapWaitPeer_Type.__name__ = "TruthValue"
_CdslVTPppChapWaitPeer_Object = MibTableColumn
cdslVTPppChapWaitPeer = _CdslVTPppChapWaitPeer_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 2, 2, 1, 15),
    _CdslVTPppChapWaitPeer_Type()
)
cdslVTPppChapWaitPeer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVTPppChapWaitPeer.setStatus("current")
if mibBuilder.loadTexts:
    cdslVTPppChapWaitPeer.setDescription("This object is used to specify that the system will not authenticate to a peer requesting CHAP authentication until after the peer has authenticated to this system. To disable this function, set this object to 'false'. That is the system will handle the peer authentication requesting even if a peer has not authenticate itself yet.")


class _CdslVTPppPapUserName_Type(DisplayString):
    """Custom type cdslVTPppPapUserName based on DisplayString"""
    defaultValue = OctetString("")

    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CdslVTPppPapUserName_Type.__name__ = "DisplayString"
_CdslVTPppPapUserName_Object = MibTableColumn
cdslVTPppPapUserName = _CdslVTPppPapUserName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 2, 2, 1, 16),
    _CdslVTPppPapUserName_Type()
)
cdslVTPppPapUserName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVTPppPapUserName.setStatus("current")
if mibBuilder.loadTexts:
    cdslVTPppPapUserName.setDescription("This object is used to specify the PPP PAP user name that will be sent to a peer device. Please refer to the description of cdslVTPppPassword to see the interaction.")


class _CdslVTPppPapPassword_Type(DisplayString):
    """Custom type cdslVTPppPapPassword based on DisplayString"""
    defaultValue = OctetString("")

    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CdslVTPppPapPassword_Type.__name__ = "DisplayString"
_CdslVTPppPapPassword_Object = MibTableColumn
cdslVTPppPapPassword = _CdslVTPppPapPassword_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 2, 2, 1, 17),
    _CdslVTPppPapPassword_Type()
)
cdslVTPppPapPassword.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVTPppPapPassword.setStatus("current")
if mibBuilder.loadTexts:
    cdslVTPppPapPassword.setDescription("This object is used to specify the PPP PAP authentication password. The system only utilizes the user name and password when both cdslVTPppUserName and cdslVTPppPassword are non-empty strings. To enforce this the following mechanism is applied. When both are empty strings, set any single one into non-empty string would automatically set the other into the same string. When set any into empty string, the other object would be set to empty string too automatically.")


class _CdslVTPppPapEncrypType_Type(TruthValue):
    """Custom type cdslVTPppPapEncrypType based on TruthValue"""
    defaultValue = 2


_CdslVTPppPapEncrypType_Type.__name__ = "TruthValue"
_CdslVTPppPapEncrypType_Object = MibTableColumn
cdslVTPppPapEncrypType = _CdslVTPppPapEncrypType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 2, 2, 1, 18),
    _CdslVTPppPapEncrypType_Type()
)
cdslVTPppPapEncrypType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVTPppPapEncrypType.setStatus("current")
if mibBuilder.loadTexts:
    cdslVTPppPapEncrypType.setDescription("This object is used to specify whether to encrypt the PAP password. Only effective when cdslVTPppPapPassword is non-empty.")


class _CdslVTPppUseTacacs_Type(Integer32):
    """Custom type cdslVTPppUseTacacs based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("no", 1),
          ("yes", 2),
          ("singleLine", 3))
    )


_CdslVTPppUseTacacs_Type.__name__ = "Integer32"
_CdslVTPppUseTacacs_Object = MibTableColumn
cdslVTPppUseTacacs = _CdslVTPppUseTacacs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 2, 2, 1, 19),
    _CdslVTPppUseTacacs_Type()
)
cdslVTPppUseTacacs.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVTPppUseTacacs.setStatus("current")
if mibBuilder.loadTexts:
    cdslVTPppUseTacacs.setDescription("This object is used to specify whether to enable TACACS for PPP authentication. SingleLine means yes and plus to accept username and password in the username field that is in single line.")


class _CdslVTRowStatus_Type(RowStatus):
    """Custom type cdslVTRowStatus based on RowStatus"""
    defaultValue = 1


_CdslVTRowStatus_Type.__name__ = "RowStatus"
_CdslVTRowStatus_Object = MibTableColumn
cdslVTRowStatus = _CdslVTRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 2, 2, 1, 20),
    _CdslVTRowStatus_Type()
)
cdslVTRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVTRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdslVTRowStatus.setDescription("This object is used to create a new row or modify or delete an existing row in this table.")
_CdslLocalIpAddrPool_ObjectIdentity = ObjectIdentity
cdslLocalIpAddrPool = _CdslLocalIpAddrPool_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 3)
)
_CdslLocalIpAddrPoolNumberTable_Object = MibTable
cdslLocalIpAddrPoolNumberTable = _CdslLocalIpAddrPoolNumberTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cdslLocalIpAddrPoolNumberTable.setStatus("current")
if mibBuilder.loadTexts:
    cdslLocalIpAddrPoolNumberTable.setDescription("This table indicates the number of IP address pools that are presently set up in each NRP.")
_CdslLocalIpAddrPoolNumberEntry_Object = MibTableRow
cdslLocalIpAddrPoolNumberEntry = _CdslLocalIpAddrPoolNumberEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 3, 1, 1)
)
cdslLocalIpAddrPoolNumberEntry.setIndexNames(
    (0, "CISCO-DSL-PROVISION-MIB", "cdslNrpSlotIndex"),
)
if mibBuilder.loadTexts:
    cdslLocalIpAddrPoolNumberEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdslLocalIpAddrPoolNumberEntry.setDescription("Entries are read only.")


class _CdslMaxLocalIpAddrPools_Type(Unsigned32):
    """Custom type cdslMaxLocalIpAddrPools based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CdslMaxLocalIpAddrPools_Type.__name__ = "Unsigned32"
_CdslMaxLocalIpAddrPools_Object = MibTableColumn
cdslMaxLocalIpAddrPools = _CdslMaxLocalIpAddrPools_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 3, 1, 1, 1),
    _CdslMaxLocalIpAddrPools_Type()
)
cdslMaxLocalIpAddrPools.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdslMaxLocalIpAddrPools.setStatus("current")
if mibBuilder.loadTexts:
    cdslMaxLocalIpAddrPools.setDescription("Maximum number of local IP address pools allowed in a NRP.")


class _CdslLocalIpAddrPools_Type(Gauge32):
    """Custom type cdslLocalIpAddrPools based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CdslLocalIpAddrPools_Type.__name__ = "Gauge32"
_CdslLocalIpAddrPools_Object = MibTableColumn
cdslLocalIpAddrPools = _CdslLocalIpAddrPools_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 3, 1, 1, 2),
    _CdslLocalIpAddrPools_Type()
)
cdslLocalIpAddrPools.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdslLocalIpAddrPools.setStatus("current")
if mibBuilder.loadTexts:
    cdslLocalIpAddrPools.setDescription("The number of local IP address pools presently set up.")
_CdslLocalIpAddrPoolTable_Object = MibTable
cdslLocalIpAddrPoolTable = _CdslLocalIpAddrPoolTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 3, 2)
)
if mibBuilder.loadTexts:
    cdslLocalIpAddrPoolTable.setStatus("current")
if mibBuilder.loadTexts:
    cdslLocalIpAddrPoolTable.setDescription("This table defines the IP local address pool. An IP address pool may have a single entry in the table. The ranges of a pool are represented in the cdslLocalIPAddrRangeTable.")
_CdslLocalIpAddrPoolEntry_Object = MibTableRow
cdslLocalIpAddrPoolEntry = _CdslLocalIpAddrPoolEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 3, 2, 1)
)
cdslLocalIpAddrPoolEntry.setIndexNames(
    (0, "CISCO-DSL-PROVISION-MIB", "cdslNrpSlotIndex"),
    (0, "CISCO-DSL-PROVISION-MIB", "cdslLocalIpAddrPoolName"),
)
if mibBuilder.loadTexts:
    cdslLocalIpAddrPoolEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdslLocalIpAddrPoolEntry.setDescription("This list contains IP pool entry. The entry is read-only. The creation or the deletion of an entry will be a by-product of the entry in the cdslLocalIPAddrRangeTable. When an entry is created and activated in that table, an entry in this table will come into existance if it is not already so. When an entry is deleted in that table, if there is no other entry existing in that table with the same cdslNrpSlotIndex and cdslLocalIpAddrPoolName, the netry in this table with the same indices will diappear from the table.")


class _CdslLocalIpAddrPoolName_Type(DisplayString):
    """Custom type cdslLocalIpAddrPoolName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CdslLocalIpAddrPoolName_Type.__name__ = "DisplayString"
_CdslLocalIpAddrPoolName_Object = MibTableColumn
cdslLocalIpAddrPoolName = _CdslLocalIpAddrPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 3, 2, 1, 1),
    _CdslLocalIpAddrPoolName_Type()
)
cdslLocalIpAddrPoolName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdslLocalIpAddrPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cdslLocalIpAddrPoolName.setDescription("A unique and non-empty string for the pool. The name can not be modified once created.")


class _CdslLocalIpAddrPoolFreeAddresses_Type(Unsigned32):
    """Custom type cdslLocalIpAddrPoolFreeAddresses based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CdslLocalIpAddrPoolFreeAddresses_Type.__name__ = "Unsigned32"
_CdslLocalIpAddrPoolFreeAddresses_Object = MibTableColumn
cdslLocalIpAddrPoolFreeAddresses = _CdslLocalIpAddrPoolFreeAddresses_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 3, 2, 1, 2),
    _CdslLocalIpAddrPoolFreeAddresses_Type()
)
cdslLocalIpAddrPoolFreeAddresses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdslLocalIpAddrPoolFreeAddresses.setStatus("current")
if mibBuilder.loadTexts:
    cdslLocalIpAddrPoolFreeAddresses.setDescription("The number of IP addresses still available for use in the pool. Please notice that the number is for the whole pool, not for the individual range.")


class _CdslLocalIpAddrPoolInUseAddresses_Type(Unsigned32):
    """Custom type cdslLocalIpAddrPoolInUseAddresses based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CdslLocalIpAddrPoolInUseAddresses_Type.__name__ = "Unsigned32"
_CdslLocalIpAddrPoolInUseAddresses_Object = MibTableColumn
cdslLocalIpAddrPoolInUseAddresses = _CdslLocalIpAddrPoolInUseAddresses_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 3, 2, 1, 3),
    _CdslLocalIpAddrPoolInUseAddresses_Type()
)
cdslLocalIpAddrPoolInUseAddresses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdslLocalIpAddrPoolInUseAddresses.setStatus("current")
if mibBuilder.loadTexts:
    cdslLocalIpAddrPoolInUseAddresses.setDescription("The number of addresses currently in use in the pool. Please notice that the number is for the whole pool, not for the individual range.")
_CdslLocalIpAddrRangeTable_Object = MibTable
cdslLocalIpAddrRangeTable = _CdslLocalIpAddrRangeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 3, 3)
)
if mibBuilder.loadTexts:
    cdslLocalIpAddrRangeTable.setStatus("current")
if mibBuilder.loadTexts:
    cdslLocalIpAddrRangeTable.setDescription("This table defines the IP local address pool ranges. An IP address pool may have a single entry or multiple entries in the table, since an IP address pool can have multiple dis-continuous ranges. Each range will have a separate entry in the table.")
_CdslLocalIpAddrRangeEntry_Object = MibTableRow
cdslLocalIpAddrRangeEntry = _CdslLocalIpAddrRangeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 3, 3, 1)
)
cdslLocalIpAddrRangeEntry.setIndexNames(
    (0, "CISCO-DSL-PROVISION-MIB", "cdslNrpSlotIndex"),
    (0, "CISCO-DSL-PROVISION-MIB", "cdslLocalIpAddrRangeLowAddr"),
    (0, "CISCO-DSL-PROVISION-MIB", "cdslLocalIpAddrRangeHighAddr"),
    (0, "CISCO-DSL-PROVISION-MIB", "cdslLocalIpAddrPoolName"),
)
if mibBuilder.loadTexts:
    cdslLocalIpAddrRangeEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdslLocalIpAddrRangeEntry.setDescription("This list contains IP pool range entry. User may create a new entry or delete an existing entry. When creating an entry, after its activation, an entry in the cdslLocalIpAddrPoolTable will exist if it is not already so. When destroying an entry, if the range is the only range in the pool, the range entry will be destroyed and the pool entry will disappear from the cdslLocalIpAddrPoolTable.")
_CdslLocalIpAddrRangeLowAddr_Type = IpAddress
_CdslLocalIpAddrRangeLowAddr_Object = MibTableColumn
cdslLocalIpAddrRangeLowAddr = _CdslLocalIpAddrRangeLowAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 3, 3, 1, 1),
    _CdslLocalIpAddrRangeLowAddr_Type()
)
cdslLocalIpAddrRangeLowAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdslLocalIpAddrRangeLowAddr.setStatus("current")
if mibBuilder.loadTexts:
    cdslLocalIpAddrRangeLowAddr.setDescription("The low range of this IP address pool range. This must be lower than the pool's high range.")
_CdslLocalIpAddrRangeHighAddr_Type = IpAddress
_CdslLocalIpAddrRangeHighAddr_Object = MibTableColumn
cdslLocalIpAddrRangeHighAddr = _CdslLocalIpAddrRangeHighAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 3, 3, 1, 2),
    _CdslLocalIpAddrRangeHighAddr_Type()
)
cdslLocalIpAddrRangeHighAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdslLocalIpAddrRangeHighAddr.setStatus("current")
if mibBuilder.loadTexts:
    cdslLocalIpAddrRangeHighAddr.setDescription("The high range of this IP address pool range. This must be higher than the pool's low range.")
_CdslLocalIpAddrRangeRowStatus_Type = RowStatus
_CdslLocalIpAddrRangeRowStatus_Object = MibTableColumn
cdslLocalIpAddrRangeRowStatus = _CdslLocalIpAddrRangeRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 3, 3, 1, 3),
    _CdslLocalIpAddrRangeRowStatus_Type()
)
cdslLocalIpAddrRangeRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslLocalIpAddrRangeRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdslLocalIpAddrRangeRowStatus.setDescription("This object is used to create a new row or delete an existing row in this table.")
_CdslAtmPvc_ObjectIdentity = ObjectIdentity
cdslAtmPvc = _CdslAtmPvc_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 4)
)
_CdslPppOverAtmPvcNumberTable_Object = MibTable
cdslPppOverAtmPvcNumberTable = _CdslPppOverAtmPvcNumberTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cdslPppOverAtmPvcNumberTable.setStatus("current")
if mibBuilder.loadTexts:
    cdslPppOverAtmPvcNumberTable.setDescription("This table reflects the number of PVCs of PPP encapsulation presently set up in each NRP.")
_CdslPppOverAtmPvcNumberEntry_Object = MibTableRow
cdslPppOverAtmPvcNumberEntry = _CdslPppOverAtmPvcNumberEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 4, 1, 1)
)
cdslPppOverAtmPvcNumberEntry.setIndexNames(
    (0, "CISCO-DSL-PROVISION-MIB", "cdslNrpSlotIndex"),
)
if mibBuilder.loadTexts:
    cdslPppOverAtmPvcNumberEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdslPppOverAtmPvcNumberEntry.setDescription("Each entry represents the responding NRP.")


class _CdslPppOverAtmPvcs_Type(Gauge32):
    """Custom type cdslPppOverAtmPvcs based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CdslPppOverAtmPvcs_Type.__name__ = "Gauge32"
_CdslPppOverAtmPvcs_Object = MibTableColumn
cdslPppOverAtmPvcs = _CdslPppOverAtmPvcs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 4, 1, 1, 1),
    _CdslPppOverAtmPvcs_Type()
)
cdslPppOverAtmPvcs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdslPppOverAtmPvcs.setStatus("current")
if mibBuilder.loadTexts:
    cdslPppOverAtmPvcs.setDescription("The number of atm pvcs that are presently set up with PPP encapsulation. The number of all atm PVCs and the maximum number of PVCs are provided by AToM Mib.")
_CdslAtmPvcTable_Object = MibTable
cdslAtmPvcTable = _CdslAtmPvcTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 4, 2)
)
if mibBuilder.loadTexts:
    cdslAtmPvcTable.setStatus("current")
if mibBuilder.loadTexts:
    cdslAtmPvcTable.setDescription("This table includes configuration parameters for ATM PVCs with PPP encapsulation. The vc-mode ATM PVC management approach is used as the PVC creating method, which greatly simplifies configuration by using of vc-class. The PVCs which were created using atm pvc cli commands can only be read or deleted from snmp. In case of reading, only the values of vpi, vci, sub-interface number, encapsulation, virtual template number and row status are meaningful. When trying to set any object of these PVCs, a GEN_ERROR returns except for the row status object. To indicate a PVC is created with old pvc syntax, the value of cdslAtmPvcClass will be set into '!'.")
_CdslAtmPvcEntry_Object = MibTableRow
cdslAtmPvcEntry = _CdslAtmPvcEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 4, 2, 1)
)
cdslAtmPvcEntry.setIndexNames(
    (0, "CISCO-DSL-PROVISION-MIB", "cdslNrpSlotIndex"),
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-DSL-PROVISION-MIB", "cdslAtmPvcVpi"),
    (0, "CISCO-DSL-PROVISION-MIB", "cdslAtmPvcVci"),
)
if mibBuilder.loadTexts:
    cdslAtmPvcEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdslAtmPvcEntry.setDescription("The IfIndex by which the table is indexed, is the ATM interface index in which the PVC is created. The only object that is allowed to change the value while the row status is 'active' is cdslAtmPvcClass. Please refer to the description of cdslAtmPvcRowStatus for more information.")


class _CdslAtmPvcVpi_Type(Integer32):
    """Custom type cdslAtmPvcVpi based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CdslAtmPvcVpi_Type.__name__ = "Integer32"
_CdslAtmPvcVpi_Object = MibTableColumn
cdslAtmPvcVpi = _CdslAtmPvcVpi_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 4, 2, 1, 1),
    _CdslAtmPvcVpi_Type()
)
cdslAtmPvcVpi.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdslAtmPvcVpi.setStatus("current")
if mibBuilder.loadTexts:
    cdslAtmPvcVpi.setDescription("The virtual path identifier of the PVC. Please note that it is routing processor's VPI number.")


class _CdslAtmPvcVci_Type(Integer32):
    """Custom type cdslAtmPvcVci based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CdslAtmPvcVci_Type.__name__ = "Integer32"
_CdslAtmPvcVci_Object = MibTableColumn
cdslAtmPvcVci = _CdslAtmPvcVci_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 4, 2, 1, 2),
    _CdslAtmPvcVci_Type()
)
cdslAtmPvcVci.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdslAtmPvcVci.setStatus("current")
if mibBuilder.loadTexts:
    cdslAtmPvcVci.setDescription("The virtual channel identifier of the PVC. Please note that it is routing processor's VCI number.")


class _CdslAtmPvcName_Type(DisplayString):
    """Custom type cdslAtmPvcName based on DisplayString"""
    defaultValue = OctetString("")

    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CdslAtmPvcName_Type.__name__ = "DisplayString"
_CdslAtmPvcName_Object = MibTableColumn
cdslAtmPvcName = _CdslAtmPvcName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 4, 2, 1, 3),
    _CdslAtmPvcName_Type()
)
cdslAtmPvcName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslAtmPvcName.setStatus("current")
if mibBuilder.loadTexts:
    cdslAtmPvcName.setDescription("This object can be used to identify the PVC. Unique name for each PVC is desired if assigned.")


class _CdslAtmPvcSubIfNumber_Type(Integer32):
    """Custom type cdslAtmPvcSubIfNumber based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CdslAtmPvcSubIfNumber_Type.__name__ = "Integer32"
_CdslAtmPvcSubIfNumber_Object = MibTableColumn
cdslAtmPvcSubIfNumber = _CdslAtmPvcSubIfNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 4, 2, 1, 4),
    _CdslAtmPvcSubIfNumber_Type()
)
cdslAtmPvcSubIfNumber.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslAtmPvcSubIfNumber.setStatus("current")
if mibBuilder.loadTexts:
    cdslAtmPvcSubIfNumber.setDescription("This object indicates the ios sub-interface number if this PVC belongs to an atm sub-interface. Once the pvc exists, the value can not be modified. If the PVC is created under the ATM interface level and not a subinterface level, the object shall be zero.")


class _CdslAtmPvcClass_Type(DisplayString):
    """Custom type cdslAtmPvcClass based on DisplayString"""
    defaultValue = OctetString("default-vc-class")

    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CdslAtmPvcClass_Type.__name__ = "DisplayString"
_CdslAtmPvcClass_Object = MibTableColumn
cdslAtmPvcClass = _CdslAtmPvcClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 4, 2, 1, 5),
    _CdslAtmPvcClass_Type()
)
cdslAtmPvcClass.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslAtmPvcClass.setStatus("current")
if mibBuilder.loadTexts:
    cdslAtmPvcClass.setDescription("This object indicates the vc-class to inherit when the named vc-class exists. If the object is to set into an empty string, the default value 'default-vc-class' will be used. If the 'default-vc-class' class does exist, it will be created and the encapsulation is set to aal5ciscoppp and the virtual template number is set to the largest virtual template number allowed. If the specified virtual template does not exist, it will be created with no specific configuration. If the specified vc-class does not exist, a new vc-class will be created in the same way as the default-vc-class is. If the specified vc-class exists and its encapsulation is not 'aal5mux' or 'aal5ciscoppp', an error will be returned.")


class _CdslAtmPvcQosType_Type(Integer32):
    """Custom type cdslAtmPvcQosType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("ubrDefault", 0),
          ("cbr", 1),
          ("ubr", 2),
          ("ubrPlus", 3),
          ("vbrRt", 4),
          ("vbrNrt", 5),
          ("abr", 6),
          ("max", 7))
    )


_CdslAtmPvcQosType_Type.__name__ = "Integer32"
_CdslAtmPvcQosType_Object = MibTableColumn
cdslAtmPvcQosType = _CdslAtmPvcQosType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 4, 2, 1, 6),
    _CdslAtmPvcQosType_Type()
)
cdslAtmPvcQosType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdslAtmPvcQosType.setStatus("current")
if mibBuilder.loadTexts:
    cdslAtmPvcQosType.setDescription("Quality of Service type of this PVC.")


class _CdslAtmPvcAbrPCR_Type(Unsigned32):
    """Custom type cdslAtmPvcAbrPCR based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CdslAtmPvcAbrPCR_Type.__name__ = "Unsigned32"
_CdslAtmPvcAbrPCR_Object = MibTableColumn
cdslAtmPvcAbrPCR = _CdslAtmPvcAbrPCR_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 4, 2, 1, 7),
    _CdslAtmPvcAbrPCR_Type()
)
cdslAtmPvcAbrPCR.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdslAtmPvcAbrPCR.setStatus("current")
if mibBuilder.loadTexts:
    cdslAtmPvcAbrPCR.setUnits("kbps")
if mibBuilder.loadTexts:
    cdslAtmPvcAbrPCR.setDescription("Availabe bit rate (Abr) peak cell rate(PCR) of this PVC.")


class _CdslAtmPvcAbrMCR_Type(Unsigned32):
    """Custom type cdslAtmPvcAbrMCR based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1),
    )


_CdslAtmPvcAbrMCR_Type.__name__ = "Unsigned32"
_CdslAtmPvcAbrMCR_Object = MibTableColumn
cdslAtmPvcAbrMCR = _CdslAtmPvcAbrMCR_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 4, 2, 1, 8),
    _CdslAtmPvcAbrMCR_Type()
)
cdslAtmPvcAbrMCR.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdslAtmPvcAbrMCR.setStatus("current")
if mibBuilder.loadTexts:
    cdslAtmPvcAbrMCR.setUnits("kbps")
if mibBuilder.loadTexts:
    cdslAtmPvcAbrMCR.setDescription("Abr Minimum Guaranteed Cell Rate(MCR) of this PVC.")


class _CdslAtmPvcAbrIORIF_Type(Unsigned32):
    """Custom type cdslAtmPvcAbrIORIF based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CdslAtmPvcAbrIORIF_Type.__name__ = "Unsigned32"
_CdslAtmPvcAbrIORIF_Object = MibTableColumn
cdslAtmPvcAbrIORIF = _CdslAtmPvcAbrIORIF_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 4, 2, 1, 9),
    _CdslAtmPvcAbrIORIF_Type()
)
cdslAtmPvcAbrIORIF.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdslAtmPvcAbrIORIF.setStatus("current")
if mibBuilder.loadTexts:
    cdslAtmPvcAbrIORIF.setDescription("Abr inverse of rate increase factor (1/rif) of this PVC.")


class _CdslAtmPvcAbrIORDF_Type(Unsigned32):
    """Custom type cdslAtmPvcAbrIORDF based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CdslAtmPvcAbrIORDF_Type.__name__ = "Unsigned32"
_CdslAtmPvcAbrIORDF_Object = MibTableColumn
cdslAtmPvcAbrIORDF = _CdslAtmPvcAbrIORDF_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 4, 2, 1, 10),
    _CdslAtmPvcAbrIORDF_Type()
)
cdslAtmPvcAbrIORDF.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdslAtmPvcAbrIORDF.setStatus("current")
if mibBuilder.loadTexts:
    cdslAtmPvcAbrIORDF.setDescription("Abr inverse of rate decrease factor (1/rdf) of this PVC.")


class _CdslAtmPvcBroadcast_Type(Integer32):
    """Custom type cdslAtmPvcBroadcast based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("false", 0),
          ("true", 1),
          ("unknown", 2))
    )


_CdslAtmPvcBroadcast_Type.__name__ = "Integer32"
_CdslAtmPvcBroadcast_Object = MibTableColumn
cdslAtmPvcBroadcast = _CdslAtmPvcBroadcast_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 4, 2, 1, 11),
    _CdslAtmPvcBroadcast_Type()
)
cdslAtmPvcBroadcast.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdslAtmPvcBroadcast.setStatus("current")
if mibBuilder.loadTexts:
    cdslAtmPvcBroadcast.setDescription("This object indicates whether to allow broadcast or not.")


class _CdslAtmPvcEncapsulation_Type(Integer32):
    """Custom type cdslAtmPvcEncapsulation based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("default", 0),
          ("aal5snap", 1),
          ("aal5mux", 2),
          ("aal5nlpid", 3),
          ("aal34smds", 4),
          ("aal5ilmi", 5),
          ("aal5qsaal", 6),
          ("aal5ciscoppp", 7))
    )


_CdslAtmPvcEncapsulation_Type.__name__ = "Integer32"
_CdslAtmPvcEncapsulation_Object = MibTableColumn
cdslAtmPvcEncapsulation = _CdslAtmPvcEncapsulation_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 4, 2, 1, 12),
    _CdslAtmPvcEncapsulation_Type()
)
cdslAtmPvcEncapsulation.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdslAtmPvcEncapsulation.setStatus("current")
if mibBuilder.loadTexts:
    cdslAtmPvcEncapsulation.setDescription("This object indicates encapsulation method of this PVC.")


class _CdslAtmPvcMuxLinkType_Type(Integer32):
    """Custom type cdslAtmPvcMuxLinkType based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("ip", 1),
          ("ppp", 2))
    )


_CdslAtmPvcMuxLinkType_Type.__name__ = "Integer32"
_CdslAtmPvcMuxLinkType_Object = MibTableColumn
cdslAtmPvcMuxLinkType = _CdslAtmPvcMuxLinkType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 4, 2, 1, 13),
    _CdslAtmPvcMuxLinkType_Type()
)
cdslAtmPvcMuxLinkType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslAtmPvcMuxLinkType.setStatus("current")
if mibBuilder.loadTexts:
    cdslAtmPvcMuxLinkType.setDescription("This object can be used to This object is used to specify the link type if the encapsulation is aal5mux. 1 -- ip and 2 -- ppp.")


class _CdslAtmPvcVirtualTemplate_Type(Integer32):
    """Custom type cdslAtmPvcVirtualTemplate based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CdslAtmPvcVirtualTemplate_Type.__name__ = "Integer32"
_CdslAtmPvcVirtualTemplate_Object = MibTableColumn
cdslAtmPvcVirtualTemplate = _CdslAtmPvcVirtualTemplate_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 4, 2, 1, 14),
    _CdslAtmPvcVirtualTemplate_Type()
)
cdslAtmPvcVirtualTemplate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslAtmPvcVirtualTemplate.setStatus("current")
if mibBuilder.loadTexts:
    cdslAtmPvcVirtualTemplate.setDescription("The virtual template number configured for the PVC.")


class _CdslAtmPvcILMIManage_Type(Integer32):
    """Custom type cdslAtmPvcILMIManage based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("false", 0),
          ("true", 1),
          ("unknown", 2))
    )


_CdslAtmPvcILMIManage_Type.__name__ = "Integer32"
_CdslAtmPvcILMIManage_Object = MibTableColumn
cdslAtmPvcILMIManage = _CdslAtmPvcILMIManage_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 4, 2, 1, 15),
    _CdslAtmPvcILMIManage_Type()
)
cdslAtmPvcILMIManage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdslAtmPvcILMIManage.setStatus("current")
if mibBuilder.loadTexts:
    cdslAtmPvcILMIManage.setDescription("This object indicates whether to ilmi manage or not.")


class _CdslAtmPvcInarp_Type(Unsigned32):
    """Custom type cdslAtmPvcInarp based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 60),
    )


_CdslAtmPvcInarp_Type.__name__ = "Unsigned32"
_CdslAtmPvcInarp_Object = MibTableColumn
cdslAtmPvcInarp = _CdslAtmPvcInarp_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 4, 2, 1, 16),
    _CdslAtmPvcInarp_Type()
)
cdslAtmPvcInarp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdslAtmPvcInarp.setStatus("current")
if mibBuilder.loadTexts:
    cdslAtmPvcInarp.setDescription("This object indicates the InARP Frequency in minutes (Only meaningful in aal5snap encapsulation).")


class _CdslAtmPvcOamRetryUpCount_Type(Unsigned32):
    """Custom type cdslAtmPvcOamRetryUpCount based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 600),
    )


_CdslAtmPvcOamRetryUpCount_Type.__name__ = "Unsigned32"
_CdslAtmPvcOamRetryUpCount_Object = MibTableColumn
cdslAtmPvcOamRetryUpCount = _CdslAtmPvcOamRetryUpCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 4, 2, 1, 17),
    _CdslAtmPvcOamRetryUpCount_Type()
)
cdslAtmPvcOamRetryUpCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdslAtmPvcOamRetryUpCount.setStatus("current")
if mibBuilder.loadTexts:
    cdslAtmPvcOamRetryUpCount.setDescription("This object indicates the OAM retry count before declaring a VC is up.")


class _CdslAtmPvcOamRetryDownCount_Type(Unsigned32):
    """Custom type cdslAtmPvcOamRetryDownCount based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 600),
    )


_CdslAtmPvcOamRetryDownCount_Type.__name__ = "Unsigned32"
_CdslAtmPvcOamRetryDownCount_Object = MibTableColumn
cdslAtmPvcOamRetryDownCount = _CdslAtmPvcOamRetryDownCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 4, 2, 1, 18),
    _CdslAtmPvcOamRetryDownCount_Type()
)
cdslAtmPvcOamRetryDownCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdslAtmPvcOamRetryDownCount.setStatus("current")
if mibBuilder.loadTexts:
    cdslAtmPvcOamRetryDownCount.setDescription("This object indicates the OAM retry count before declaring a VC is down.")


class _CdslAtmPvcOamPvcManaged_Type(Integer32):
    """Custom type cdslAtmPvcOamPvcManaged based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("false", 0),
          ("true", 1),
          ("unknown", 2))
    )


_CdslAtmPvcOamPvcManaged_Type.__name__ = "Integer32"
_CdslAtmPvcOamPvcManaged_Object = MibTableColumn
cdslAtmPvcOamPvcManaged = _CdslAtmPvcOamPvcManaged_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 4, 2, 1, 19),
    _CdslAtmPvcOamPvcManaged_Type()
)
cdslAtmPvcOamPvcManaged.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdslAtmPvcOamPvcManaged.setStatus("current")
if mibBuilder.loadTexts:
    cdslAtmPvcOamPvcManaged.setDescription("This object indicates whether to enable VC management on OAM in this PVC.")


class _CdslAtmPvcOamPvcLF_Type(Unsigned32):
    """Custom type cdslAtmPvcOamPvcLF based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 600),
    )


_CdslAtmPvcOamPvcLF_Type.__name__ = "Unsigned32"
_CdslAtmPvcOamPvcLF_Object = MibTableColumn
cdslAtmPvcOamPvcLF = _CdslAtmPvcOamPvcLF_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 4, 2, 1, 20),
    _CdslAtmPvcOamPvcLF_Type()
)
cdslAtmPvcOamPvcLF.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdslAtmPvcOamPvcLF.setStatus("current")
if mibBuilder.loadTexts:
    cdslAtmPvcOamPvcLF.setDescription("This object indicates the OAM loopback frequency(seconds) for this PVC.")
_CdslAtmPvcProtocolIpBC_Type = TruthValue
_CdslAtmPvcProtocolIpBC_Object = MibTableColumn
cdslAtmPvcProtocolIpBC = _CdslAtmPvcProtocolIpBC_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 4, 2, 1, 21),
    _CdslAtmPvcProtocolIpBC_Type()
)
cdslAtmPvcProtocolIpBC.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdslAtmPvcProtocolIpBC.setStatus("current")
if mibBuilder.loadTexts:
    cdslAtmPvcProtocolIpBC.setDescription("Pseudo-broadcast on the protocol IP inarp connections or not (Only meaningful in aal5snap encapsulation).")
_CdslAtmPvcProtocolIpxBC_Type = TruthValue
_CdslAtmPvcProtocolIpxBC_Object = MibTableColumn
cdslAtmPvcProtocolIpxBC = _CdslAtmPvcProtocolIpxBC_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 4, 2, 1, 22),
    _CdslAtmPvcProtocolIpxBC_Type()
)
cdslAtmPvcProtocolIpxBC.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdslAtmPvcProtocolIpxBC.setStatus("current")
if mibBuilder.loadTexts:
    cdslAtmPvcProtocolIpxBC.setDescription("This object indicates whether to allow Pseudo-broadcast on the protocol IPX inarp connections or not (Only meaningful in aal5snap encapsulation).")


class _CdslAtmPvcUbrPCR_Type(Unsigned32):
    """Custom type cdslAtmPvcUbrPCR based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 155000),
    )


_CdslAtmPvcUbrPCR_Type.__name__ = "Unsigned32"
_CdslAtmPvcUbrPCR_Object = MibTableColumn
cdslAtmPvcUbrPCR = _CdslAtmPvcUbrPCR_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 4, 2, 1, 23),
    _CdslAtmPvcUbrPCR_Type()
)
cdslAtmPvcUbrPCR.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdslAtmPvcUbrPCR.setStatus("current")
if mibBuilder.loadTexts:
    cdslAtmPvcUbrPCR.setUnits("kbps")
if mibBuilder.loadTexts:
    cdslAtmPvcUbrPCR.setDescription("This object indicates the Ubr Peak Cell Rate.")


class _CdslAtmPvcUbrPlusPCR_Type(Unsigned32):
    """Custom type cdslAtmPvcUbrPlusPCR based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 155000),
    )


_CdslAtmPvcUbrPlusPCR_Type.__name__ = "Unsigned32"
_CdslAtmPvcUbrPlusPCR_Object = MibTableColumn
cdslAtmPvcUbrPlusPCR = _CdslAtmPvcUbrPlusPCR_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 4, 2, 1, 24),
    _CdslAtmPvcUbrPlusPCR_Type()
)
cdslAtmPvcUbrPlusPCR.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdslAtmPvcUbrPlusPCR.setStatus("current")
if mibBuilder.loadTexts:
    cdslAtmPvcUbrPlusPCR.setUnits("kbps")
if mibBuilder.loadTexts:
    cdslAtmPvcUbrPlusPCR.setDescription("This object indicates the Ubr+ Peak Cell Rate.")


class _CdslAtmPvcUbrPlusMCR_Type(Unsigned32):
    """Custom type cdslAtmPvcUbrPlusMCR based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1),
    )


_CdslAtmPvcUbrPlusMCR_Type.__name__ = "Unsigned32"
_CdslAtmPvcUbrPlusMCR_Object = MibTableColumn
cdslAtmPvcUbrPlusMCR = _CdslAtmPvcUbrPlusMCR_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 4, 2, 1, 25),
    _CdslAtmPvcUbrPlusMCR_Type()
)
cdslAtmPvcUbrPlusMCR.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdslAtmPvcUbrPlusMCR.setStatus("current")
if mibBuilder.loadTexts:
    cdslAtmPvcUbrPlusMCR.setUnits("kbps")
if mibBuilder.loadTexts:
    cdslAtmPvcUbrPlusMCR.setDescription("This object indicates the Ubr+ Minimum Guaranteed Cell Rate.")


class _CdslAtmPvcVbrNrtPCR_Type(Unsigned32):
    """Custom type cdslAtmPvcVbrNrtPCR based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 155000),
    )


_CdslAtmPvcVbrNrtPCR_Type.__name__ = "Unsigned32"
_CdslAtmPvcVbrNrtPCR_Object = MibTableColumn
cdslAtmPvcVbrNrtPCR = _CdslAtmPvcVbrNrtPCR_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 4, 2, 1, 26),
    _CdslAtmPvcVbrNrtPCR_Type()
)
cdslAtmPvcVbrNrtPCR.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdslAtmPvcVbrNrtPCR.setStatus("current")
if mibBuilder.loadTexts:
    cdslAtmPvcVbrNrtPCR.setUnits("kbps")
if mibBuilder.loadTexts:
    cdslAtmPvcVbrNrtPCR.setDescription("This object indicates the Vbr-Nrt Peak Cell Rate.")


class _CdslAtmPvcVbrNrtSCR_Type(Unsigned32):
    """Custom type cdslAtmPvcVbrNrtSCR based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1),
    )


_CdslAtmPvcVbrNrtSCR_Type.__name__ = "Unsigned32"
_CdslAtmPvcVbrNrtSCR_Object = MibTableColumn
cdslAtmPvcVbrNrtSCR = _CdslAtmPvcVbrNrtSCR_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 4, 2, 1, 27),
    _CdslAtmPvcVbrNrtSCR_Type()
)
cdslAtmPvcVbrNrtSCR.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdslAtmPvcVbrNrtSCR.setStatus("current")
if mibBuilder.loadTexts:
    cdslAtmPvcVbrNrtSCR.setUnits("kbps")
if mibBuilder.loadTexts:
    cdslAtmPvcVbrNrtSCR.setDescription("This object indicates the Vbr-Nrt Sustainable Cell Rate.")


class _CdslAtmPvcRowStatus_Type(RowStatus):
    """Custom type cdslAtmPvcRowStatus based on RowStatus"""
    defaultValue = 1


_CdslAtmPvcRowStatus_Type.__name__ = "RowStatus"
_CdslAtmPvcRowStatus_Object = MibTableColumn
cdslAtmPvcRowStatus = _CdslAtmPvcRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 4, 2, 1, 28),
    _CdslAtmPvcRowStatus_Type()
)
cdslAtmPvcRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslAtmPvcRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdslAtmPvcRowStatus.setDescription("This object is used to create a new row or modify or delete an existing row in this table. When the row is created, but the minimun set of parameters is not all set, the status is 'notReady'. There is no PVC corresponding to it. The minimum set of parameters required to activate an entry is cdslAtmPvcSubIfNumber.")
_CdslVcClass_ObjectIdentity = ObjectIdentity
cdslVcClass = _CdslVcClass_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5)
)
_CdslVcClassNumberTable_Object = MibTable
cdslVcClassNumberTable = _CdslVcClassNumberTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 1)
)
if mibBuilder.loadTexts:
    cdslVcClassNumberTable.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassNumberTable.setDescription("This table reflects the number of VC classes that are presently set up in each NRP.")
_CdslVcClassNumberEntry_Object = MibTableRow
cdslVcClassNumberEntry = _CdslVcClassNumberEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 1, 1)
)
cdslVcClassNumberEntry.setIndexNames(
    (0, "CISCO-DSL-PROVISION-MIB", "cdslNrpSlotIndex"),
)
if mibBuilder.loadTexts:
    cdslVcClassNumberEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassNumberEntry.setDescription("Entries are read only.")


class _CdslMaxVcClasses_Type(Unsigned32):
    """Custom type cdslMaxVcClasses based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CdslMaxVcClasses_Type.__name__ = "Unsigned32"
_CdslMaxVcClasses_Object = MibTableColumn
cdslMaxVcClasses = _CdslMaxVcClasses_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 1, 1, 1),
    _CdslMaxVcClasses_Type()
)
cdslMaxVcClasses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdslMaxVcClasses.setStatus("current")
if mibBuilder.loadTexts:
    cdslMaxVcClasses.setDescription("This object indicates the maximum number of VC classes allowed.")


class _CdslVcClasses_Type(Gauge32):
    """Custom type cdslVcClasses based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CdslVcClasses_Type.__name__ = "Gauge32"
_CdslVcClasses_Object = MibTableColumn
cdslVcClasses = _CdslVcClasses_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 1, 1, 2),
    _CdslVcClasses_Type()
)
cdslVcClasses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdslVcClasses.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClasses.setDescription("This object indicates the number of VC classes presently set in each NRP identified by cdslNrpSlotIndex.")
_CdslVcClassTable_Object = MibTable
cdslVcClassTable = _CdslVcClassTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 2)
)
if mibBuilder.loadTexts:
    cdslVcClassTable.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassTable.setDescription("The entries in this table are vc-classes with at least one parameter configured. In other words, empty classes (with name only) will not be present in this table.")
_CdslVcClassEntry_Object = MibTableRow
cdslVcClassEntry = _CdslVcClassEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 2, 1)
)
cdslVcClassEntry.setIndexNames(
    (0, "CISCO-DSL-PROVISION-MIB", "cdslNrpSlotIndex"),
    (0, "CISCO-DSL-PROVISION-MIB", "cdslVcClassName"),
)
if mibBuilder.loadTexts:
    cdslVcClassEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassEntry.setDescription("The VC Class entry is read-create. Each entry represents a VC class.")


class _CdslVcClassName_Type(DisplayString):
    """Custom type cdslVcClassName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CdslVcClassName_Type.__name__ = "DisplayString"
_CdslVcClassName_Object = MibTableColumn
cdslVcClassName = _CdslVcClassName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 2, 1, 1),
    _CdslVcClassName_Type()
)
cdslVcClassName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdslVcClassName.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassName.setDescription("This object is used to identify the vc class.")


class _CdslVcClassType_Type(Integer32):
    """Custom type cdslVcClassType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("atm", 1),
          ("funi", 2))
    )


_CdslVcClassType_Type.__name__ = "Integer32"
_CdslVcClassType_Object = MibTableColumn
cdslVcClassType = _CdslVcClassType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 2, 1, 2),
    _CdslVcClassType_Type()
)
cdslVcClassType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdslVcClassType.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassType.setDescription("This object indicates the type of the vc class. Atm is for Asynchronous transfer mode and funi for frame user network interface.")


class _CdslVcClassQosType_Type(Integer32):
    """Custom type cdslVcClassQosType based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("ubrDefault", 0),
          ("cbr", 1),
          ("ubr", 2),
          ("ubrPlus", 3),
          ("vbrRt", 4),
          ("vbrNrt", 5),
          ("abr", 6),
          ("max", 7))
    )


_CdslVcClassQosType_Type.__name__ = "Integer32"
_CdslVcClassQosType_Object = MibTableColumn
cdslVcClassQosType = _CdslVcClassQosType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 2, 1, 3),
    _CdslVcClassQosType_Type()
)
cdslVcClassQosType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVcClassQosType.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassQosType.setDescription("This object specifies the QOS type of the vc class.")


class _CdslVcClassAbrPCR_Type(Integer32):
    """Custom type cdslVcClassAbrPCR based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(56, 155000),
    )


_CdslVcClassAbrPCR_Type.__name__ = "Integer32"
_CdslVcClassAbrPCR_Object = MibTableColumn
cdslVcClassAbrPCR = _CdslVcClassAbrPCR_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 2, 1, 4),
    _CdslVcClassAbrPCR_Type()
)
cdslVcClassAbrPCR.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVcClassAbrPCR.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassAbrPCR.setUnits("kbps")
if mibBuilder.loadTexts:
    cdslVcClassAbrPCR.setDescription("This object specifies Abr Peak Cell Rate.")


class _CdslVcClassAbrMcr_Type(Integer32):
    """Custom type cdslVcClassAbrMcr based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 155000),
    )


_CdslVcClassAbrMcr_Type.__name__ = "Integer32"
_CdslVcClassAbrMcr_Object = MibTableColumn
cdslVcClassAbrMcr = _CdslVcClassAbrMcr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 2, 1, 5),
    _CdslVcClassAbrMcr_Type()
)
cdslVcClassAbrMcr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVcClassAbrMcr.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassAbrMcr.setUnits("kbps")
if mibBuilder.loadTexts:
    cdslVcClassAbrMcr.setDescription("This object specifies Minimum Guaranteed Cell Rate. It shall be smaller than cdslVcClassAbrPCR.")


class _CdslVcClassAbrIORIF_Type(Integer32):
    """Custom type cdslVcClassAbrIORIF based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 15),
    )


_CdslVcClassAbrIORIF_Type.__name__ = "Integer32"
_CdslVcClassAbrIORIF_Object = MibTableColumn
cdslVcClassAbrIORIF = _CdslVcClassAbrIORIF_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 2, 1, 6),
    _CdslVcClassAbrIORIF_Type()
)
cdslVcClassAbrIORIF.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVcClassAbrIORIF.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassAbrIORIF.setDescription("This object specifies Abr inverse of rate increase factor (1/rif) to the power of two. Note that the actual value in the system is the power of two of this object. That is, for example, a value 5 of this object means 2**5 = 32 in the system for AbrIORIF. Range (0..15) to the power of two is the range (1..32768).")


class _CdslVcClassAbrIORDF_Type(Integer32):
    """Custom type cdslVcClassAbrIORDF based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 15),
    )


_CdslVcClassAbrIORDF_Type.__name__ = "Integer32"
_CdslVcClassAbrIORDF_Object = MibTableColumn
cdslVcClassAbrIORDF = _CdslVcClassAbrIORDF_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 2, 1, 7),
    _CdslVcClassAbrIORDF_Type()
)
cdslVcClassAbrIORDF.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVcClassAbrIORDF.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassAbrIORDF.setDescription("Abr inverse of rate decrease factor (1/rdf) to the power of two. Note that the actual value is the power of two of this object. For example, value 5 of this object means 2**5 = 32. Range (0..15) to the power of two is the range (1..32768).")


class _CdslVcClassBroadcast_Type(Integer32):
    """Custom type cdslVcClassBroadcast based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("false", 0),
          ("true", 1),
          ("unknown", 2))
    )


_CdslVcClassBroadcast_Type.__name__ = "Integer32"
_CdslVcClassBroadcast_Object = MibTableColumn
cdslVcClassBroadcast = _CdslVcClassBroadcast_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 2, 1, 8),
    _CdslVcClassBroadcast_Type()
)
cdslVcClassBroadcast.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVcClassBroadcast.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassBroadcast.setDescription("This object indicates whether to allow broadcast or not. When set the value, do not use unknown.")


class _CdslVcClassEncapsulation_Type(Integer32):
    """Custom type cdslVcClassEncapsulation based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("default", 0),
          ("aal5snap", 1),
          ("aal5mux", 2),
          ("aal5nlpid", 3),
          ("aal34smds", 4),
          ("aal5ilmi", 5),
          ("aal5qsaal", 6),
          ("aal5ciscoppp", 7))
    )


_CdslVcClassEncapsulation_Type.__name__ = "Integer32"
_CdslVcClassEncapsulation_Object = MibTableColumn
cdslVcClassEncapsulation = _CdslVcClassEncapsulation_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 2, 1, 9),
    _CdslVcClassEncapsulation_Type()
)
cdslVcClassEncapsulation.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVcClassEncapsulation.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassEncapsulation.setDescription("This object specifies encapsulation method.")


class _CdslVcClassMuxLinkType_Type(Integer32):
    """Custom type cdslVcClassMuxLinkType based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("ip", 1),
          ("ppp", 2))
    )


_CdslVcClassMuxLinkType_Type.__name__ = "Integer32"
_CdslVcClassMuxLinkType_Object = MibTableColumn
cdslVcClassMuxLinkType = _CdslVcClassMuxLinkType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 2, 1, 10),
    _CdslVcClassMuxLinkType_Type()
)
cdslVcClassMuxLinkType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVcClassMuxLinkType.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassMuxLinkType.setDescription("This object is used to specify the link type if the encapsulation is aal5mux. 1 for IP and 2 for PPP.")


class _CdslVcClassVirtualTemplate_Type(Integer32):
    """Custom type cdslVcClassVirtualTemplate based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CdslVcClassVirtualTemplate_Type.__name__ = "Integer32"
_CdslVcClassVirtualTemplate_Object = MibTableColumn
cdslVcClassVirtualTemplate = _CdslVcClassVirtualTemplate_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 2, 1, 11),
    _CdslVcClassVirtualTemplate_Type()
)
cdslVcClassVirtualTemplate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVcClassVirtualTemplate.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassVirtualTemplate.setDescription("The virtual template number. Value zero means not configured.")


class _CdslVcClassIdleTimeout_Type(Integer32):
    """Custom type cdslVcClassIdleTimeout based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2000000),
    )


_CdslVcClassIdleTimeout_Type.__name__ = "Integer32"
_CdslVcClassIdleTimeout_Object = MibTableColumn
cdslVcClassIdleTimeout = _CdslVcClassIdleTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 2, 1, 12),
    _CdslVcClassIdleTimeout_Type()
)
cdslVcClassIdleTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVcClassIdleTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassIdleTimeout.setDescription("This object specifies idle timeout.")


class _CdslVcClassIdleMTR_Type(Integer32):
    """Custom type cdslVcClassIdleMTR based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 155000),
    )


_CdslVcClassIdleMTR_Type.__name__ = "Integer32"
_CdslVcClassIdleMTR_Object = MibTableColumn
cdslVcClassIdleMTR = _CdslVcClassIdleMTR_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 2, 1, 13),
    _CdslVcClassIdleMTR_Type()
)
cdslVcClassIdleMTR.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVcClassIdleMTR.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassIdleMTR.setUnits("kbps")
if mibBuilder.loadTexts:
    cdslVcClassIdleMTR.setDescription("This object specifies the minimum traffic rate to keep the connection.")


class _CdslVcClassILMIManage_Type(Integer32):
    """Custom type cdslVcClassILMIManage based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("false", 0),
          ("true", 1),
          ("unknown", 2))
    )


_CdslVcClassILMIManage_Type.__name__ = "Integer32"
_CdslVcClassILMIManage_Object = MibTableColumn
cdslVcClassILMIManage = _CdslVcClassILMIManage_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 2, 1, 14),
    _CdslVcClassILMIManage_Type()
)
cdslVcClassILMIManage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVcClassILMIManage.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassILMIManage.setDescription("This object specifies whether to allow ilmi manage or not. When set the value, do not use unknown.")


class _CdslVcClassInarp_Type(Integer32):
    """Custom type cdslVcClassInarp based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 60),
    )


_CdslVcClassInarp_Type.__name__ = "Integer32"
_CdslVcClassInarp_Object = MibTableColumn
cdslVcClassInarp = _CdslVcClassInarp_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 2, 1, 15),
    _CdslVcClassInarp_Type()
)
cdslVcClassInarp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVcClassInarp.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassInarp.setDescription("This object specifies InARP Frequency in minutes.")


class _CdslVcClassOamRetryUpCount_Type(Integer32):
    """Custom type cdslVcClassOamRetryUpCount based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 600),
    )


_CdslVcClassOamRetryUpCount_Type.__name__ = "Integer32"
_CdslVcClassOamRetryUpCount_Object = MibTableColumn
cdslVcClassOamRetryUpCount = _CdslVcClassOamRetryUpCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 2, 1, 16),
    _CdslVcClassOamRetryUpCount_Type()
)
cdslVcClassOamRetryUpCount.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVcClassOamRetryUpCount.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassOamRetryUpCount.setDescription("OAM retry count before declaring a VC is up")


class _CdslVcClassOamRetryDownCount_Type(Integer32):
    """Custom type cdslVcClassOamRetryDownCount based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 600),
    )


_CdslVcClassOamRetryDownCount_Type.__name__ = "Integer32"
_CdslVcClassOamRetryDownCount_Object = MibTableColumn
cdslVcClassOamRetryDownCount = _CdslVcClassOamRetryDownCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 2, 1, 17),
    _CdslVcClassOamRetryDownCount_Type()
)
cdslVcClassOamRetryDownCount.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVcClassOamRetryDownCount.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassOamRetryDownCount.setDescription("OAM retry count before declaring a VC is down")


class _CdslVcClassOamPvcManaged_Type(Integer32):
    """Custom type cdslVcClassOamPvcManaged based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("false", 0),
          ("true", 1),
          ("unknown", 2))
    )


_CdslVcClassOamPvcManaged_Type.__name__ = "Integer32"
_CdslVcClassOamPvcManaged_Object = MibTableColumn
cdslVcClassOamPvcManaged = _CdslVcClassOamPvcManaged_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 2, 1, 18),
    _CdslVcClassOamPvcManaged_Type()
)
cdslVcClassOamPvcManaged.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVcClassOamPvcManaged.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassOamPvcManaged.setDescription("This object specifies whether to enable VC management on OAM in a PVC. When set the value, do not use unknown.")


class _CdslVcClassOamPvcLF_Type(Integer32):
    """Custom type cdslVcClassOamPvcLF based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 600),
    )


_CdslVcClassOamPvcLF_Type.__name__ = "Integer32"
_CdslVcClassOamPvcLF_Object = MibTableColumn
cdslVcClassOamPvcLF = _CdslVcClassOamPvcLF_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 2, 1, 19),
    _CdslVcClassOamPvcLF_Type()
)
cdslVcClassOamPvcLF.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVcClassOamPvcLF.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassOamPvcLF.setUnits("seconds")
if mibBuilder.loadTexts:
    cdslVcClassOamPvcLF.setDescription("This object specifies the OAM loopback frequency.")


class _CdslVcClassOamSvcManaged_Type(Integer32):
    """Custom type cdslVcClassOamSvcManaged based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("false", 0),
          ("true", 1),
          ("unknown", 2))
    )


_CdslVcClassOamSvcManaged_Type.__name__ = "Integer32"
_CdslVcClassOamSvcManaged_Object = MibTableColumn
cdslVcClassOamSvcManaged = _CdslVcClassOamSvcManaged_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 2, 1, 20),
    _CdslVcClassOamSvcManaged_Type()
)
cdslVcClassOamSvcManaged.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVcClassOamSvcManaged.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassOamSvcManaged.setDescription("This object specifies whether to enable VC management on OAM on SVC SVC. When set the value, do not use unknown.")


class _CdslVcClassOamSvcLF_Type(Integer32):
    """Custom type cdslVcClassOamSvcLF based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 600),
    )


_CdslVcClassOamSvcLF_Type.__name__ = "Integer32"
_CdslVcClassOamSvcLF_Object = MibTableColumn
cdslVcClassOamSvcLF = _CdslVcClassOamSvcLF_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 2, 1, 21),
    _CdslVcClassOamSvcLF_Type()
)
cdslVcClassOamSvcLF.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVcClassOamSvcLF.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassOamSvcLF.setUnits("seconds")
if mibBuilder.loadTexts:
    cdslVcClassOamSvcLF.setDescription("This object specifies the OAM loopback frequency for SVC")
_CdslVcClassProtocolIpBC_Type = TruthValue
_CdslVcClassProtocolIpBC_Object = MibTableColumn
cdslVcClassProtocolIpBC = _CdslVcClassProtocolIpBC_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 2, 1, 22),
    _CdslVcClassProtocolIpBC_Type()
)
cdslVcClassProtocolIpBC.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVcClassProtocolIpBC.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassProtocolIpBC.setDescription("This object specifies whether to allow the pseudo-broadcast on the protocol IP inarp connections or not.")
_CdslVcClassProtocolIpxBC_Type = TruthValue
_CdslVcClassProtocolIpxBC_Object = MibTableColumn
cdslVcClassProtocolIpxBC = _CdslVcClassProtocolIpxBC_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 2, 1, 23),
    _CdslVcClassProtocolIpxBC_Type()
)
cdslVcClassProtocolIpxBC.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVcClassProtocolIpxBC.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassProtocolIpxBC.setDescription("This object specifies whether to allow the pseudo-broadcast on the protocol IPX inarp connections or not.")


class _CdslVcClassTransmitPriority_Type(Integer32):
    """Custom type cdslVcClassTransmitPriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CdslVcClassTransmitPriority_Type.__name__ = "Integer32"
_CdslVcClassTransmitPriority_Object = MibTableColumn
cdslVcClassTransmitPriority = _CdslVcClassTransmitPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 2, 1, 24),
    _CdslVcClassTransmitPriority_Type()
)
cdslVcClassTransmitPriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVcClassTransmitPriority.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassTransmitPriority.setDescription("This object specifies the transmit priority.")


class _CdslVcClassUbrPCR_Type(Integer32):
    """Custom type cdslVcClassUbrPCR based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 155000),
    )


_CdslVcClassUbrPCR_Type.__name__ = "Integer32"
_CdslVcClassUbrPCR_Object = MibTableColumn
cdslVcClassUbrPCR = _CdslVcClassUbrPCR_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 2, 1, 25),
    _CdslVcClassUbrPCR_Type()
)
cdslVcClassUbrPCR.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVcClassUbrPCR.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassUbrPCR.setUnits("kbps")
if mibBuilder.loadTexts:
    cdslVcClassUbrPCR.setDescription("This object specifies the Ubr Peak Cell Rate.")


class _CdslVcClassUbrInputPCR_Type(Integer32):
    """Custom type cdslVcClassUbrInputPCR based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 155000),
    )


_CdslVcClassUbrInputPCR_Type.__name__ = "Integer32"
_CdslVcClassUbrInputPCR_Object = MibTableColumn
cdslVcClassUbrInputPCR = _CdslVcClassUbrInputPCR_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 2, 1, 26),
    _CdslVcClassUbrInputPCR_Type()
)
cdslVcClassUbrInputPCR.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVcClassUbrInputPCR.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassUbrInputPCR.setUnits("kbps")
if mibBuilder.loadTexts:
    cdslVcClassUbrInputPCR.setDescription("This object specifies the Ubr Input Peak Cell Rate.")


class _CdslVcClassUbrPlusPCR_Type(Integer32):
    """Custom type cdslVcClassUbrPlusPCR based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 155000),
    )


_CdslVcClassUbrPlusPCR_Type.__name__ = "Integer32"
_CdslVcClassUbrPlusPCR_Object = MibTableColumn
cdslVcClassUbrPlusPCR = _CdslVcClassUbrPlusPCR_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 2, 1, 27),
    _CdslVcClassUbrPlusPCR_Type()
)
cdslVcClassUbrPlusPCR.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVcClassUbrPlusPCR.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassUbrPlusPCR.setUnits("kbps")
if mibBuilder.loadTexts:
    cdslVcClassUbrPlusPCR.setDescription("This object specifies the Ubr+ Peak Cell Rate.")


class _CdslVcClassUbrPlusMCR_Type(Integer32):
    """Custom type cdslVcClassUbrPlusMCR based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 155000),
    )


_CdslVcClassUbrPlusMCR_Type.__name__ = "Integer32"
_CdslVcClassUbrPlusMCR_Object = MibTableColumn
cdslVcClassUbrPlusMCR = _CdslVcClassUbrPlusMCR_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 2, 1, 28),
    _CdslVcClassUbrPlusMCR_Type()
)
cdslVcClassUbrPlusMCR.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVcClassUbrPlusMCR.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassUbrPlusMCR.setUnits("kbps")
if mibBuilder.loadTexts:
    cdslVcClassUbrPlusMCR.setDescription("This object specifies the Ubr+ Minimum Guaranteed Cell Rate. It shall be smaller than cdslVcClassUbrPlusPCR.")


class _CdslVcClassUbrPlusInputPCR_Type(Integer32):
    """Custom type cdslVcClassUbrPlusInputPCR based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 155000),
    )


_CdslVcClassUbrPlusInputPCR_Type.__name__ = "Integer32"
_CdslVcClassUbrPlusInputPCR_Object = MibTableColumn
cdslVcClassUbrPlusInputPCR = _CdslVcClassUbrPlusInputPCR_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 2, 1, 29),
    _CdslVcClassUbrPlusInputPCR_Type()
)
cdslVcClassUbrPlusInputPCR.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVcClassUbrPlusInputPCR.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassUbrPlusInputPCR.setUnits("kbps")
if mibBuilder.loadTexts:
    cdslVcClassUbrPlusInputPCR.setDescription("This object specifies the Ubr+ Input Peak Cell Rate.")


class _CdslVcClassUbrPlusInputMCR_Type(Integer32):
    """Custom type cdslVcClassUbrPlusInputMCR based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 155000),
    )


_CdslVcClassUbrPlusInputMCR_Type.__name__ = "Integer32"
_CdslVcClassUbrPlusInputMCR_Object = MibTableColumn
cdslVcClassUbrPlusInputMCR = _CdslVcClassUbrPlusInputMCR_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 2, 1, 30),
    _CdslVcClassUbrPlusInputMCR_Type()
)
cdslVcClassUbrPlusInputMCR.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVcClassUbrPlusInputMCR.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassUbrPlusInputMCR.setUnits("kbps")
if mibBuilder.loadTexts:
    cdslVcClassUbrPlusInputMCR.setDescription("This object specifies the Ubr+ Input Minimum Cell Rate. It shall be smaller than cdslVcClassUbrPlusInputPCR.")


class _CdslVcClassVbrNrtPCR_Type(Integer32):
    """Custom type cdslVcClassVbrNrtPCR based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 155000),
    )


_CdslVcClassVbrNrtPCR_Type.__name__ = "Integer32"
_CdslVcClassVbrNrtPCR_Object = MibTableColumn
cdslVcClassVbrNrtPCR = _CdslVcClassVbrNrtPCR_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 2, 1, 31),
    _CdslVcClassVbrNrtPCR_Type()
)
cdslVcClassVbrNrtPCR.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVcClassVbrNrtPCR.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassVbrNrtPCR.setUnits("kbps")
if mibBuilder.loadTexts:
    cdslVcClassVbrNrtPCR.setDescription("This object specifies the Vbr-Nrt Peak Cell Rate.")


class _CdslVcClassVbrNrtSCR_Type(Integer32):
    """Custom type cdslVcClassVbrNrtSCR based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1),
    )


_CdslVcClassVbrNrtSCR_Type.__name__ = "Integer32"
_CdslVcClassVbrNrtSCR_Object = MibTableColumn
cdslVcClassVbrNrtSCR = _CdslVcClassVbrNrtSCR_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 2, 1, 32),
    _CdslVcClassVbrNrtSCR_Type()
)
cdslVcClassVbrNrtSCR.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVcClassVbrNrtSCR.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassVbrNrtSCR.setUnits("kbps")
if mibBuilder.loadTexts:
    cdslVcClassVbrNrtSCR.setDescription("This object specifies the Vbr-Nrt Sustainable Cell Rate. It shall be smaller than cdslVcClassVbrNrtPCR.")


class _CdslVcClassVbrNrtInputBP_Type(Integer32):
    """Custom type cdslVcClassVbrNrtInputBP based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65536),
    )


_CdslVcClassVbrNrtInputBP_Type.__name__ = "Integer32"
_CdslVcClassVbrNrtInputBP_Object = MibTableColumn
cdslVcClassVbrNrtInputBP = _CdslVcClassVbrNrtInputBP_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 2, 1, 33),
    _CdslVcClassVbrNrtInputBP_Type()
)
cdslVcClassVbrNrtInputBP.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVcClassVbrNrtInputBP.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassVbrNrtInputBP.setDescription("This object specifies the Vbr-Nrt Input Burst Parameter: rounded on AIP to the nearest 32, used as is on NPM.")


class _CdslVcClassVbrNrtInputPCR_Type(Integer32):
    """Custom type cdslVcClassVbrNrtInputPCR based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 155000),
    )


_CdslVcClassVbrNrtInputPCR_Type.__name__ = "Integer32"
_CdslVcClassVbrNrtInputPCR_Object = MibTableColumn
cdslVcClassVbrNrtInputPCR = _CdslVcClassVbrNrtInputPCR_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 2, 1, 34),
    _CdslVcClassVbrNrtInputPCR_Type()
)
cdslVcClassVbrNrtInputPCR.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVcClassVbrNrtInputPCR.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassVbrNrtInputPCR.setUnits("kbps")
if mibBuilder.loadTexts:
    cdslVcClassVbrNrtInputPCR.setDescription("This object specifies the Vbr-Nrt Input Peak Cell Rate.")


class _CdslVcClassVbrNrtInputSCR_Type(Integer32):
    """Custom type cdslVcClassVbrNrtInputSCR based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1),
    )


_CdslVcClassVbrNrtInputSCR_Type.__name__ = "Integer32"
_CdslVcClassVbrNrtInputSCR_Object = MibTableColumn
cdslVcClassVbrNrtInputSCR = _CdslVcClassVbrNrtInputSCR_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 2, 1, 35),
    _CdslVcClassVbrNrtInputSCR_Type()
)
cdslVcClassVbrNrtInputSCR.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVcClassVbrNrtInputSCR.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassVbrNrtInputSCR.setUnits("kbps")
if mibBuilder.loadTexts:
    cdslVcClassVbrNrtInputSCR.setDescription("This object specifies the Vbr-Nrt Input Sustainable Cell Rate. It shall be smaller than cdslVcClassVbrNrtInputPCR.")


class _CdslVcClassVbrNrtInputMBS_Type(Integer32):
    """Custom type cdslVcClassVbrNrtInputMBS based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65536),
    )


_CdslVcClassVbrNrtInputMBS_Type.__name__ = "Integer32"
_CdslVcClassVbrNrtInputMBS_Object = MibTableColumn
cdslVcClassVbrNrtInputMBS = _CdslVcClassVbrNrtInputMBS_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 2, 1, 36),
    _CdslVcClassVbrNrtInputMBS_Type()
)
cdslVcClassVbrNrtInputMBS.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVcClassVbrNrtInputMBS.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassVbrNrtInputMBS.setUnits("cells")
if mibBuilder.loadTexts:
    cdslVcClassVbrNrtInputMBS.setDescription("This object specifies the Input Maximum Burst Size.")


class _CdslVcClassRowStatus_Type(RowStatus):
    """Custom type cdslVcClassRowStatus based on RowStatus"""
    defaultValue = 1


_CdslVcClassRowStatus_Type.__name__ = "RowStatus"
_CdslVcClassRowStatus_Object = MibTableColumn
cdslVcClassRowStatus = _CdslVcClassRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 1, 5, 2, 1, 37),
    _CdslVcClassRowStatus_Type()
)
cdslVcClassRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdslVcClassRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdslVcClassRowStatus.setDescription("This object is used to create a new row or modify or delete an existing row in this table. The return value of this object is always 'active', if the row exists. To delete the row, set the value to 'destroy'. When creating a new row, 'createAndGo' is the default value and method even if 'createAndWait' is specified. The row and the VC class will be created. When deleting a vc class, if there is still reference to it, it is made invisibile. Otherwise, it is removed physically.")
_CiscoDslProvMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
ciscoDslProvMIBNotificationPrefix = _CiscoDslProvMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 2)
)
_CiscoDslProvMIBConformance_ObjectIdentity = ObjectIdentity
ciscoDslProvMIBConformance = _CiscoDslProvMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 3)
)
_CiscoDslProvMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoDslProvMIBCompliances = _CiscoDslProvMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 3, 1)
)
_CiscoDslProvMIBGroups_ObjectIdentity = ObjectIdentity
ciscoDslProvMIBGroups = _CiscoDslProvMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 3, 2)
)

# Managed Objects groups

ciscoNrpSlotGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 3, 2, 1)
)
ciscoNrpSlotGroup.setObjects(
      *(("CISCO-DSL-PROVISION-MIB", "cdslMaxNrps"),
        ("CISCO-DSL-PROVISION-MIB", "cdslNrpNumber"),
        ("CISCO-DSL-PROVISION-MIB", "cdslNrpIpAddress"))
)
if mibBuilder.loadTexts:
    ciscoNrpSlotGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoNrpSlotGroup.setDescription("The DSL Provision NRP Slot Group.")

ciscoVirtualTemplateGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 3, 2, 2)
)
ciscoVirtualTemplateGroup.setObjects(
      *(("CISCO-DSL-PROVISION-MIB", "cdslMaxVirtualTemplates"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVirtualTemplates"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVTIpAddressMethod"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVTIpAddress"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVTIpAddressMask"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVTIpIfIndex"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVTPeerIpAddressMethod"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVTPeerIpAddrPool"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVTPppAuthPap"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVTPppAuthChap"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVTPppAuthMSChap"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVTPppChapHost"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVTPppChapPassword"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVTPppChapEncrypType"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVTPppChapRefuse"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVTPppChapWaitPeer"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVTPppPapUserName"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVTPppPapPassword"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVTPppPapEncrypType"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVTPppUseTacacs"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVTRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoVirtualTemplateGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVirtualTemplateGroup.setDescription("The DSL Provision Virtual Template Interface Group.")

ciscoIpPoolGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 3, 2, 3)
)
ciscoIpPoolGroup.setObjects(
      *(("CISCO-DSL-PROVISION-MIB", "cdslLocalIpAddrPools"),
        ("CISCO-DSL-PROVISION-MIB", "cdslMaxLocalIpAddrPools"),
        ("CISCO-DSL-PROVISION-MIB", "cdslLocalIpAddrPoolFreeAddresses"),
        ("CISCO-DSL-PROVISION-MIB", "cdslLocalIpAddrPoolInUseAddresses"),
        ("CISCO-DSL-PROVISION-MIB", "cdslLocalIpAddrRangeRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoIpPoolGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpPoolGroup.setDescription("The DSL Provision IP Pool Group.")

ciscoDslPVCGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 3, 2, 4)
)
ciscoDslPVCGroup.setObjects(
      *(("CISCO-DSL-PROVISION-MIB", "cdslPppOverAtmPvcs"),
        ("CISCO-DSL-PROVISION-MIB", "cdslAtmPvcName"),
        ("CISCO-DSL-PROVISION-MIB", "cdslAtmPvcSubIfNumber"),
        ("CISCO-DSL-PROVISION-MIB", "cdslAtmPvcClass"),
        ("CISCO-DSL-PROVISION-MIB", "cdslAtmPvcAbrPCR"),
        ("CISCO-DSL-PROVISION-MIB", "cdslAtmPvcAbrIORIF"),
        ("CISCO-DSL-PROVISION-MIB", "cdslAtmPvcAbrIORDF"),
        ("CISCO-DSL-PROVISION-MIB", "cdslAtmPvcBroadcast"),
        ("CISCO-DSL-PROVISION-MIB", "cdslAtmPvcEncapsulation"),
        ("CISCO-DSL-PROVISION-MIB", "cdslAtmPvcMuxLinkType"),
        ("CISCO-DSL-PROVISION-MIB", "cdslAtmPvcILMIManage"),
        ("CISCO-DSL-PROVISION-MIB", "cdslAtmPvcInarp"),
        ("CISCO-DSL-PROVISION-MIB", "cdslAtmPvcOamRetryUpCount"),
        ("CISCO-DSL-PROVISION-MIB", "cdslAtmPvcOamRetryDownCount"),
        ("CISCO-DSL-PROVISION-MIB", "cdslAtmPvcOamPvcManaged"),
        ("CISCO-DSL-PROVISION-MIB", "cdslAtmPvcOamPvcLF"),
        ("CISCO-DSL-PROVISION-MIB", "cdslAtmPvcProtocolIpBC"),
        ("CISCO-DSL-PROVISION-MIB", "cdslAtmPvcProtocolIpxBC"),
        ("CISCO-DSL-PROVISION-MIB", "cdslAtmPvcUbrPCR"),
        ("CISCO-DSL-PROVISION-MIB", "cdslAtmPvcUbrPlusPCR"),
        ("CISCO-DSL-PROVISION-MIB", "cdslAtmPvcUbrPlusMCR"),
        ("CISCO-DSL-PROVISION-MIB", "cdslAtmPvcVbrNrtPCR"),
        ("CISCO-DSL-PROVISION-MIB", "cdslAtmPvcVbrNrtSCR"),
        ("CISCO-DSL-PROVISION-MIB", "cdslAtmPvcVirtualTemplate"),
        ("CISCO-DSL-PROVISION-MIB", "cdslAtmPvcRowStatus"),
        ("CISCO-DSL-PROVISION-MIB", "cdslAtmPvcQosType"),
        ("CISCO-DSL-PROVISION-MIB", "cdslAtmPvcAbrMCR"))
)
if mibBuilder.loadTexts:
    ciscoDslPVCGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDslPVCGroup.setDescription("The DSL Provision PVC Group.")

ciscoVcClassGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 3, 2, 5)
)
ciscoVcClassGroup.setObjects(
      *(("CISCO-DSL-PROVISION-MIB", "cdslVcClasses"),
        ("CISCO-DSL-PROVISION-MIB", "cdslMaxVcClasses"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVcClassType"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVcClassQosType"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVcClassAbrPCR"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVcClassAbrMcr"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVcClassAbrIORIF"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVcClassAbrIORDF"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVcClassBroadcast"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVcClassEncapsulation"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVcClassMuxLinkType"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVcClassIdleTimeout"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVcClassIdleMTR"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVcClassILMIManage"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVcClassInarp"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVcClassOamRetryUpCount"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVcClassOamRetryDownCount"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVcClassOamPvcManaged"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVcClassOamPvcLF"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVcClassOamSvcManaged"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVcClassOamSvcLF"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVcClassProtocolIpBC"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVcClassProtocolIpxBC"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVcClassTransmitPriority"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVcClassUbrPCR"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVcClassUbrInputPCR"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVcClassUbrPlusPCR"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVcClassUbrPlusMCR"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVcClassUbrPlusInputPCR"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVcClassUbrPlusInputMCR"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVcClassVbrNrtPCR"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVcClassVbrNrtSCR"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVcClassVbrNrtInputBP"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVcClassVbrNrtInputPCR"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVcClassVbrNrtInputSCR"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVcClassVbrNrtInputMBS"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVcClassVirtualTemplate"),
        ("CISCO-DSL-PROVISION-MIB", "cdslVcClassRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoVcClassGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVcClassGroup.setDescription("The DSL Provision VC Class Group.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoDslProvMIBBasicCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 30, 3, 1, 1)
)
ciscoDslProvMIBBasicCompliance.setObjects(
      *(("CISCO-DSL-PROVISION-MIB", "ciscoNrpSlotGroup"),
        ("CISCO-DSL-PROVISION-MIB", "ciscoVirtualTemplateGroup"),
        ("CISCO-DSL-PROVISION-MIB", "ciscoIpPoolGroup"),
        ("CISCO-DSL-PROVISION-MIB", "ciscoDslPVCGroup"),
        ("CISCO-DSL-PROVISION-MIB", "ciscoVcClassGroup"))
)
if mibBuilder.loadTexts:
    ciscoDslProvMIBBasicCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDslProvMIBBasicCompliance.setDescription("The compliance statement for entities which implement the Cisco DSL Provision Management MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-DSL-PROVISION-MIB",
    **{"ciscoDslProvisionMIB": ciscoDslProvisionMIB,
       "ciscoDslProvMIBObjects": ciscoDslProvMIBObjects,
       "cdslNrpSlot": cdslNrpSlot,
       "cdslMaxNrps": cdslMaxNrps,
       "cdslNrpNumber": cdslNrpNumber,
       "cdslNrpIpAddressTable": cdslNrpIpAddressTable,
       "cdslNrpIpAddressEntry": cdslNrpIpAddressEntry,
       "cdslNrpSlotIndex": cdslNrpSlotIndex,
       "cdslNrpIpAddress": cdslNrpIpAddress,
       "cdslVirtualTemplate": cdslVirtualTemplate,
       "cdslVirtualTemplateNumberTable": cdslVirtualTemplateNumberTable,
       "cdslVirtualTemplateNumberEntry": cdslVirtualTemplateNumberEntry,
       "cdslMaxVirtualTemplates": cdslMaxVirtualTemplates,
       "cdslVirtualTemplates": cdslVirtualTemplates,
       "cdslVirtualTemplateTable": cdslVirtualTemplateTable,
       "cdslVirtualTemplateEntry": cdslVirtualTemplateEntry,
       "cdslVTIndex": cdslVTIndex,
       "cdslVTIpAddressMethod": cdslVTIpAddressMethod,
       "cdslVTIpAddress": cdslVTIpAddress,
       "cdslVTIpAddressMask": cdslVTIpAddressMask,
       "cdslVTIpIfIndex": cdslVTIpIfIndex,
       "cdslVTPeerIpAddressMethod": cdslVTPeerIpAddressMethod,
       "cdslVTPeerIpAddrPool": cdslVTPeerIpAddrPool,
       "cdslVTPppAuthChap": cdslVTPppAuthChap,
       "cdslVTPppAuthMSChap": cdslVTPppAuthMSChap,
       "cdslVTPppAuthPap": cdslVTPppAuthPap,
       "cdslVTPppChapHost": cdslVTPppChapHost,
       "cdslVTPppChapPassword": cdslVTPppChapPassword,
       "cdslVTPppChapEncrypType": cdslVTPppChapEncrypType,
       "cdslVTPppChapRefuse": cdslVTPppChapRefuse,
       "cdslVTPppChapWaitPeer": cdslVTPppChapWaitPeer,
       "cdslVTPppPapUserName": cdslVTPppPapUserName,
       "cdslVTPppPapPassword": cdslVTPppPapPassword,
       "cdslVTPppPapEncrypType": cdslVTPppPapEncrypType,
       "cdslVTPppUseTacacs": cdslVTPppUseTacacs,
       "cdslVTRowStatus": cdslVTRowStatus,
       "cdslLocalIpAddrPool": cdslLocalIpAddrPool,
       "cdslLocalIpAddrPoolNumberTable": cdslLocalIpAddrPoolNumberTable,
       "cdslLocalIpAddrPoolNumberEntry": cdslLocalIpAddrPoolNumberEntry,
       "cdslMaxLocalIpAddrPools": cdslMaxLocalIpAddrPools,
       "cdslLocalIpAddrPools": cdslLocalIpAddrPools,
       "cdslLocalIpAddrPoolTable": cdslLocalIpAddrPoolTable,
       "cdslLocalIpAddrPoolEntry": cdslLocalIpAddrPoolEntry,
       "cdslLocalIpAddrPoolName": cdslLocalIpAddrPoolName,
       "cdslLocalIpAddrPoolFreeAddresses": cdslLocalIpAddrPoolFreeAddresses,
       "cdslLocalIpAddrPoolInUseAddresses": cdslLocalIpAddrPoolInUseAddresses,
       "cdslLocalIpAddrRangeTable": cdslLocalIpAddrRangeTable,
       "cdslLocalIpAddrRangeEntry": cdslLocalIpAddrRangeEntry,
       "cdslLocalIpAddrRangeLowAddr": cdslLocalIpAddrRangeLowAddr,
       "cdslLocalIpAddrRangeHighAddr": cdslLocalIpAddrRangeHighAddr,
       "cdslLocalIpAddrRangeRowStatus": cdslLocalIpAddrRangeRowStatus,
       "cdslAtmPvc": cdslAtmPvc,
       "cdslPppOverAtmPvcNumberTable": cdslPppOverAtmPvcNumberTable,
       "cdslPppOverAtmPvcNumberEntry": cdslPppOverAtmPvcNumberEntry,
       "cdslPppOverAtmPvcs": cdslPppOverAtmPvcs,
       "cdslAtmPvcTable": cdslAtmPvcTable,
       "cdslAtmPvcEntry": cdslAtmPvcEntry,
       "cdslAtmPvcVpi": cdslAtmPvcVpi,
       "cdslAtmPvcVci": cdslAtmPvcVci,
       "cdslAtmPvcName": cdslAtmPvcName,
       "cdslAtmPvcSubIfNumber": cdslAtmPvcSubIfNumber,
       "cdslAtmPvcClass": cdslAtmPvcClass,
       "cdslAtmPvcQosType": cdslAtmPvcQosType,
       "cdslAtmPvcAbrPCR": cdslAtmPvcAbrPCR,
       "cdslAtmPvcAbrMCR": cdslAtmPvcAbrMCR,
       "cdslAtmPvcAbrIORIF": cdslAtmPvcAbrIORIF,
       "cdslAtmPvcAbrIORDF": cdslAtmPvcAbrIORDF,
       "cdslAtmPvcBroadcast": cdslAtmPvcBroadcast,
       "cdslAtmPvcEncapsulation": cdslAtmPvcEncapsulation,
       "cdslAtmPvcMuxLinkType": cdslAtmPvcMuxLinkType,
       "cdslAtmPvcVirtualTemplate": cdslAtmPvcVirtualTemplate,
       "cdslAtmPvcILMIManage": cdslAtmPvcILMIManage,
       "cdslAtmPvcInarp": cdslAtmPvcInarp,
       "cdslAtmPvcOamRetryUpCount": cdslAtmPvcOamRetryUpCount,
       "cdslAtmPvcOamRetryDownCount": cdslAtmPvcOamRetryDownCount,
       "cdslAtmPvcOamPvcManaged": cdslAtmPvcOamPvcManaged,
       "cdslAtmPvcOamPvcLF": cdslAtmPvcOamPvcLF,
       "cdslAtmPvcProtocolIpBC": cdslAtmPvcProtocolIpBC,
       "cdslAtmPvcProtocolIpxBC": cdslAtmPvcProtocolIpxBC,
       "cdslAtmPvcUbrPCR": cdslAtmPvcUbrPCR,
       "cdslAtmPvcUbrPlusPCR": cdslAtmPvcUbrPlusPCR,
       "cdslAtmPvcUbrPlusMCR": cdslAtmPvcUbrPlusMCR,
       "cdslAtmPvcVbrNrtPCR": cdslAtmPvcVbrNrtPCR,
       "cdslAtmPvcVbrNrtSCR": cdslAtmPvcVbrNrtSCR,
       "cdslAtmPvcRowStatus": cdslAtmPvcRowStatus,
       "cdslVcClass": cdslVcClass,
       "cdslVcClassNumberTable": cdslVcClassNumberTable,
       "cdslVcClassNumberEntry": cdslVcClassNumberEntry,
       "cdslMaxVcClasses": cdslMaxVcClasses,
       "cdslVcClasses": cdslVcClasses,
       "cdslVcClassTable": cdslVcClassTable,
       "cdslVcClassEntry": cdslVcClassEntry,
       "cdslVcClassName": cdslVcClassName,
       "cdslVcClassType": cdslVcClassType,
       "cdslVcClassQosType": cdslVcClassQosType,
       "cdslVcClassAbrPCR": cdslVcClassAbrPCR,
       "cdslVcClassAbrMcr": cdslVcClassAbrMcr,
       "cdslVcClassAbrIORIF": cdslVcClassAbrIORIF,
       "cdslVcClassAbrIORDF": cdslVcClassAbrIORDF,
       "cdslVcClassBroadcast": cdslVcClassBroadcast,
       "cdslVcClassEncapsulation": cdslVcClassEncapsulation,
       "cdslVcClassMuxLinkType": cdslVcClassMuxLinkType,
       "cdslVcClassVirtualTemplate": cdslVcClassVirtualTemplate,
       "cdslVcClassIdleTimeout": cdslVcClassIdleTimeout,
       "cdslVcClassIdleMTR": cdslVcClassIdleMTR,
       "cdslVcClassILMIManage": cdslVcClassILMIManage,
       "cdslVcClassInarp": cdslVcClassInarp,
       "cdslVcClassOamRetryUpCount": cdslVcClassOamRetryUpCount,
       "cdslVcClassOamRetryDownCount": cdslVcClassOamRetryDownCount,
       "cdslVcClassOamPvcManaged": cdslVcClassOamPvcManaged,
       "cdslVcClassOamPvcLF": cdslVcClassOamPvcLF,
       "cdslVcClassOamSvcManaged": cdslVcClassOamSvcManaged,
       "cdslVcClassOamSvcLF": cdslVcClassOamSvcLF,
       "cdslVcClassProtocolIpBC": cdslVcClassProtocolIpBC,
       "cdslVcClassProtocolIpxBC": cdslVcClassProtocolIpxBC,
       "cdslVcClassTransmitPriority": cdslVcClassTransmitPriority,
       "cdslVcClassUbrPCR": cdslVcClassUbrPCR,
       "cdslVcClassUbrInputPCR": cdslVcClassUbrInputPCR,
       "cdslVcClassUbrPlusPCR": cdslVcClassUbrPlusPCR,
       "cdslVcClassUbrPlusMCR": cdslVcClassUbrPlusMCR,
       "cdslVcClassUbrPlusInputPCR": cdslVcClassUbrPlusInputPCR,
       "cdslVcClassUbrPlusInputMCR": cdslVcClassUbrPlusInputMCR,
       "cdslVcClassVbrNrtPCR": cdslVcClassVbrNrtPCR,
       "cdslVcClassVbrNrtSCR": cdslVcClassVbrNrtSCR,
       "cdslVcClassVbrNrtInputBP": cdslVcClassVbrNrtInputBP,
       "cdslVcClassVbrNrtInputPCR": cdslVcClassVbrNrtInputPCR,
       "cdslVcClassVbrNrtInputSCR": cdslVcClassVbrNrtInputSCR,
       "cdslVcClassVbrNrtInputMBS": cdslVcClassVbrNrtInputMBS,
       "cdslVcClassRowStatus": cdslVcClassRowStatus,
       "ciscoDslProvMIBNotificationPrefix": ciscoDslProvMIBNotificationPrefix,
       "ciscoDslProvMIBConformance": ciscoDslProvMIBConformance,
       "ciscoDslProvMIBCompliances": ciscoDslProvMIBCompliances,
       "ciscoDslProvMIBBasicCompliance": ciscoDslProvMIBBasicCompliance,
       "ciscoDslProvMIBGroups": ciscoDslProvMIBGroups,
       "ciscoNrpSlotGroup": ciscoNrpSlotGroup,
       "ciscoVirtualTemplateGroup": ciscoVirtualTemplateGroup,
       "ciscoIpPoolGroup": ciscoIpPoolGroup,
       "ciscoDslPVCGroup": ciscoDslPVCGroup,
       "ciscoVcClassGroup": ciscoVcClassGroup}
)
