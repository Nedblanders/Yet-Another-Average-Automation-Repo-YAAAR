# SNMP MIB module (CISCO-IP-IF-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IP-IF-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:36:46 2026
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

(InterfaceIndex,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
    "ifIndex")

(InetAddress,
 InetAddressPrefixLength,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressPrefixLength",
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
 PhysAddress,
 RowStatus,
 StorageType,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention")


# MODULE-IDENTITY

ciscoIPIfMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 309)
)
if mibBuilder.loadTexts:
    ciscoIPIfMIB.setRevisions(
        ("2008-08-08 00:00",
         "2008-07-28 00:00",
         "2002-10-12 00:00",
         "2002-10-10 00:00")
    )
if mibBuilder.loadTexts:
    ciscoIPIfMIB.setLastUpdated("200808080000Z")
if mibBuilder.loadTexts:
    ciscoIPIfMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoIPIfMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoIPIfMIB.setDescription("The MIB module for configuring IP characteristics of the interfaces of a device.")


# Types definitions


# TEXTUAL-CONVENTIONS



class IpAddressCatagory(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("single", 1),
          ("primary", 2),
          ("secondary", 3))
    )

    if mibBuilder.loadTexts:
        description = "Represents the IP address category. single(1) - Indicates that the IP addressing information for this interface, has no primary/secondary category. primary(2) - Indicates that this interface provides primary IP addressing information. secondary(3) - Indicates that this interface provides a secondary IP addressing information. There may be more than one seconday IP addressing information for an interface."


# MIB Managed Objects in the order of their OIDs

_CiscoIPIfMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoIPIfMIBNotifs = _CiscoIPIfMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 309, 0)
)
_CiiIPIfNotifications_ObjectIdentity = ObjectIdentity
ciiIPIfNotifications = _CiiIPIfNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 309, 0, 0)
)
_CiscoIPIfMIBObjects_ObjectIdentity = ObjectIdentity
ciscoIPIfMIBObjects = _CiscoIPIfMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 309, 1)
)
_CiiIPAddressConfiguration_ObjectIdentity = ObjectIdentity
ciiIPAddressConfiguration = _CiiIPAddressConfiguration_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 309, 1, 1)
)


class _CiiIPAddressCategoryCap_Type(Bits):
    """Custom type ciiIPAddressCategoryCap based on Bits"""
    namedValues = NamedValues(
        *(("single", 0),
          ("primary", 1),
          ("secondary", 2))
    )

_CiiIPAddressCategoryCap_Type.__name__ = "Bits"
_CiiIPAddressCategoryCap_Object = MibScalar
ciiIPAddressCategoryCap = _CiiIPAddressCategoryCap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 309, 1, 1, 1),
    _CiiIPAddressCategoryCap_Type()
)
ciiIPAddressCategoryCap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiIPAddressCategoryCap.setStatus("current")
if mibBuilder.loadTexts:
    ciiIPAddressCategoryCap.setDescription("This object indicates what types of IP address category can be configured on this device. single(0) means that each interface on the device can be assigned only one IP address. primary(1) means that each interface on the device can be assigned an IP address as the primary one. secondary(2) means that each interface on the device can be assigned an IP address as the secondary one. Devices which has the single(0) bit set to 1, should have the primary(1) and secondary(2) bits set to 0. Likewise devices which have the primary(1) and/or secondary(2) bits set to 1, should have the single(0) set to 0.")
_CiiIPAddressTable_Object = MibTable
ciiIPAddressTable = _CiiIPAddressTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 309, 1, 1, 2)
)
if mibBuilder.loadTexts:
    ciiIPAddressTable.setStatus("current")
if mibBuilder.loadTexts:
    ciiIPAddressTable.setReference("RFC 2011")
if mibBuilder.loadTexts:
    ciiIPAddressTable.setDescription("The table of addressing information relevant to this entity's IP addresses. This is the enhancement of the ipAddrTable in IP-MIB.")
_CiiIPAddressEntry_Object = MibTableRow
ciiIPAddressEntry = _CiiIPAddressEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 309, 1, 1, 2, 1)
)
ciiIPAddressEntry.setIndexNames(
    (0, "CISCO-IP-IF-MIB", "ciiIPAddressType"),
    (0, "CISCO-IP-IF-MIB", "ciiIPAddress"),
)
if mibBuilder.loadTexts:
    ciiIPAddressEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciiIPAddressEntry.setDescription("The addressing information for one of this entity's IP addresses. The only way an entry can be created is by setting the ciiIPAddressStatus object to 'create and go' and the only way an entry can be destroyed is by setting the ciiIPAddressStatus object to 'destroy'. Any column in the entry may be modified anytime, when the value of ciiIPAddressStatus is 'active'.")
_CiiIPAddressType_Type = InetAddressType
_CiiIPAddressType_Object = MibTableColumn
ciiIPAddressType = _CiiIPAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 309, 1, 1, 2, 1, 1),
    _CiiIPAddressType_Type()
)
ciiIPAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciiIPAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ciiIPAddressType.setDescription("The type of Internet address for all the objects with SYNTAX InetAddress and InetAddressPrefixLength in this entry.")


class _CiiIPAddress_Type(InetAddress):
    """Custom type ciiIPAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 36),
    )


_CiiIPAddress_Type.__name__ = "InetAddress"
_CiiIPAddress_Object = MibTableColumn
ciiIPAddress = _CiiIPAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 309, 1, 1, 2, 1, 2),
    _CiiIPAddress_Type()
)
ciiIPAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciiIPAddress.setStatus("current")
if mibBuilder.loadTexts:
    ciiIPAddress.setDescription("The IP address to which this entry's addressing information pertains.")
_CiiIPAddressIfIndex_Type = InterfaceIndex
_CiiIPAddressIfIndex_Object = MibTableColumn
ciiIPAddressIfIndex = _CiiIPAddressIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 309, 1, 1, 2, 1, 3),
    _CiiIPAddressIfIndex_Type()
)
ciiIPAddressIfIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiIPAddressIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciiIPAddressIfIndex.setDescription("The index value which uniquely identifies the interface to which this entry is applicable. ciiIPAddressIfIndex is the same as the ifIndex of the interface associated with this ciiIPAddressEntry.")
_CiiIPAddressPrefixLength_Type = InetAddressPrefixLength
_CiiIPAddressPrefixLength_Object = MibTableColumn
ciiIPAddressPrefixLength = _CiiIPAddressPrefixLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 309, 1, 1, 2, 1, 4),
    _CiiIPAddressPrefixLength_Type()
)
ciiIPAddressPrefixLength.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiIPAddressPrefixLength.setStatus("current")
if mibBuilder.loadTexts:
    ciiIPAddressPrefixLength.setDescription("The length of the prefix associated with the IP address of this entry. A value of zero causes all addresses to match. The type of address is specified by ciiIPAddressType of this entry.")
_CiiIPAddressBroadcast_Type = InetAddress
_CiiIPAddressBroadcast_Object = MibTableColumn
ciiIPAddressBroadcast = _CiiIPAddressBroadcast_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 309, 1, 1, 2, 1, 5),
    _CiiIPAddressBroadcast_Type()
)
ciiIPAddressBroadcast.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiIPAddressBroadcast.setStatus("current")
if mibBuilder.loadTexts:
    ciiIPAddressBroadcast.setDescription("The broadcast address associated with the IP address of this entry. The type of address is specified by ciiIPAddressType of this entry.")
_CiiIPAddressCategory_Type = IpAddressCatagory
_CiiIPAddressCategory_Object = MibTableColumn
ciiIPAddressCategory = _CiiIPAddressCategory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 309, 1, 1, 2, 1, 6),
    _CiiIPAddressCategory_Type()
)
ciiIPAddressCategory.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiIPAddressCategory.setStatus("current")
if mibBuilder.loadTexts:
    ciiIPAddressCategory.setDescription("Indicates the IP address category of this entry. Setting of this object has to comply with the value of ciiIPAddressCategoryCap.")
_CiiIPAddressStatus_Type = RowStatus
_CiiIPAddressStatus_Object = MibTableColumn
ciiIPAddressStatus = _CiiIPAddressStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 309, 1, 1, 2, 1, 7),
    _CiiIPAddressStatus_Type()
)
ciiIPAddressStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiIPAddressStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciiIPAddressStatus.setDescription("This object is used to manage creation and deletion of rows in this table. ciiIPAddressStatus must be set to 'creatAndGo' to create an entry and set to 'destroy' to delete an entry. The value in any column may be modified any time even the value of this entry rowStatus object is 'active'. Caution has to be taken before destroying any entry. Example: Need to change the IP address of an interface, which provides sole network connectivity. This has to be done by destroying the entry and creating a new one. The device would loose network connectivity after the entry is destroyed. In this case, the destroy of the old entry and the creation on the new entry should be packed in the same PDU.")
_CiiIPIfAddressTable_Object = MibTable
ciiIPIfAddressTable = _CiiIPIfAddressTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 309, 1, 1, 3)
)
if mibBuilder.loadTexts:
    ciiIPIfAddressTable.setStatus("current")
if mibBuilder.loadTexts:
    ciiIPIfAddressTable.setReference("RFC 2011")
if mibBuilder.loadTexts:
    ciiIPIfAddressTable.setDescription("The table of addressing information relevant to this entity's IP addresses. This is the enhancement of the ipAddrTable in IP-MIB. This table is same as ciiIPAddressTable accept that ciiIPIfAddressIfIndex is part of the INDEX clause. This table is used to configure an IP address on a interface identified by ifIndex. Each interface can be configured with multiple IP addresses. When requested to create/delete an entry in this table, the agent also creates/deletes a correspondng entry in the ipAddrTable of rfc2011. Entries in this table are created/deleted only by network managers. Agents will typically only allow entries to be created on a subset of ifIndex values.")
_CiiIPIfAddressEntry_Object = MibTableRow
ciiIPIfAddressEntry = _CiiIPIfAddressEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 309, 1, 1, 3, 1)
)
ciiIPIfAddressEntry.setIndexNames(
    (0, "CISCO-IP-IF-MIB", "ciiIPAddressIfIndex"),
    (0, "CISCO-IP-IF-MIB", "ciiIPAddressType"),
    (0, "CISCO-IP-IF-MIB", "ciiIPAddress"),
)
if mibBuilder.loadTexts:
    ciiIPIfAddressEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciiIPIfAddressEntry.setDescription("The addressing information for one of this entity's IP addresses. The only way an entry can be created is by setting the ciiIPIfAddressStatus object to 'create and go' and the only way an entry can be destroyed is by setting the ciiIPIfAddressStatus object to 'destroy'. Any column in the entry may be modified anytime, when the value of ciiIPIfAddressStatus is 'active'.")
_CiiIPIfAddressPrefixLength_Type = InetAddressPrefixLength
_CiiIPIfAddressPrefixLength_Object = MibTableColumn
ciiIPIfAddressPrefixLength = _CiiIPIfAddressPrefixLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 309, 1, 1, 3, 1, 1),
    _CiiIPIfAddressPrefixLength_Type()
)
ciiIPIfAddressPrefixLength.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiIPIfAddressPrefixLength.setStatus("current")
if mibBuilder.loadTexts:
    ciiIPIfAddressPrefixLength.setDescription("The length of the prefix associated with the IP address of this entry. A value of zero causes all addresses to match. The type of address is specified by ciiIPAddressType of this entry. This object is same as the ciiIPAddressPrefixLength object, and changes to one will affect the other.")
_CiiIPIfAddressBroadcast_Type = InetAddress
_CiiIPIfAddressBroadcast_Object = MibTableColumn
ciiIPIfAddressBroadcast = _CiiIPIfAddressBroadcast_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 309, 1, 1, 3, 1, 2),
    _CiiIPIfAddressBroadcast_Type()
)
ciiIPIfAddressBroadcast.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiIPIfAddressBroadcast.setStatus("current")
if mibBuilder.loadTexts:
    ciiIPIfAddressBroadcast.setDescription("The broadcast address associated with the IP address of this entry. The type of address is specified by ciiIPAddressType of this entry. This object is same as the ciiIPAddressBroadcast object, and changes to one will affect the other.")
_CiiIPIfAddressCategory_Type = IpAddressCatagory
_CiiIPIfAddressCategory_Object = MibTableColumn
ciiIPIfAddressCategory = _CiiIPIfAddressCategory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 309, 1, 1, 3, 1, 3),
    _CiiIPIfAddressCategory_Type()
)
ciiIPIfAddressCategory.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiIPIfAddressCategory.setStatus("current")
if mibBuilder.loadTexts:
    ciiIPIfAddressCategory.setDescription("Indicates the IP address category of this entry. Setting of this object has to comply with the value of ciiIPAddressCategoryCap. This object is same as the ciiIPAddressCategory object, and changes to one will affect the other.")
_CiiIPIfAddressStatus_Type = RowStatus
_CiiIPIfAddressStatus_Object = MibTableColumn
ciiIPIfAddressStatus = _CiiIPIfAddressStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 309, 1, 1, 3, 1, 4),
    _CiiIPIfAddressStatus_Type()
)
ciiIPIfAddressStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiIPIfAddressStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciiIPIfAddressStatus.setDescription("This object is used to manage creation and deletion of rows in this table. ciiIPAddressStatus must be set to 'creatAndGo' to create an entry and set to 'destroy' to delete an entry. The value in any column may be modified any time even the value of this entry rowStatus object is 'active'. Caution has to be taken before destroying any entry. Example: Need to change the IP address of an interface, which provides sole network connectivity. This has to be done by destroying the entry and creating a new one. The device would loose network connectivity after the entry is destroyed. In this case, the destroy of the old entry and the creation on the new entry should be packed in the same PDU.")
_CiiHelperAddressConfiguration_ObjectIdentity = ObjectIdentity
ciiHelperAddressConfiguration = _CiiHelperAddressConfiguration_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 309, 1, 2)
)
_CiiHelperAddressTable_Object = MibTable
ciiHelperAddressTable = _CiiHelperAddressTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 309, 1, 2, 1)
)
if mibBuilder.loadTexts:
    ciiHelperAddressTable.setStatus("current")
if mibBuilder.loadTexts:
    ciiHelperAddressTable.setDescription("This table lists the IP helper addresses associated with each interface.")
_CiiHelperAddressEntry_Object = MibTableRow
ciiHelperAddressEntry = _CiiHelperAddressEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 309, 1, 2, 1, 1)
)
ciiHelperAddressEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-IP-IF-MIB", "ciiHelperAddressVrf"),
    (0, "CISCO-IP-IF-MIB", "ciiHelperAddressType"),
    (0, "CISCO-IP-IF-MIB", "ciiHelperAddress"),
)
if mibBuilder.loadTexts:
    ciiHelperAddressEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciiHelperAddressEntry.setDescription("An entry describes a single IP helper address associated with the corresponding interface, identified by the ifIndex-value assigned to the interface. A peer SNMP entity may associate a helper address with an interface by setting an instance of ciiHelperAddressStatus to 'createAndWait' or 'createAndGo'. Observe that an implementation that does not support these options must specify these limitations in an agent capabilities statement. Other management entities (e.g., the local console) may associate a helper address with an interface. In these cases, the system must automatically create a row in the ciiHelperAddressTable. A peer SNMP entity may disassociate a helper address from an interface by setting the corresponding instance of ciiHelperAddressStatus to 'destroy'. Observe an implementation that does not support this option must specify this limitation in an agent capabilities statement. Other management entities may disassociate a helper address from an interface. In these cases, the system must automatically destroy the corresponding row in the ciiHelperAddressTable. The system automatically destroys a row when the system destroys the corresponding interface in the ifTable.")


class _CiiHelperAddressVrf_Type(SnmpAdminString):
    """Custom type ciiHelperAddressVrf based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CiiHelperAddressVrf_Type.__name__ = "SnmpAdminString"
_CiiHelperAddressVrf_Object = MibTableColumn
ciiHelperAddressVrf = _CiiHelperAddressVrf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 309, 1, 2, 1, 1, 1),
    _CiiHelperAddressVrf_Type()
)
ciiHelperAddressVrf.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciiHelperAddressVrf.setStatus("current")
if mibBuilder.loadTexts:
    ciiHelperAddressVrf.setDescription("This object indicates the name assigned to the Virtual Routing and Forwarding (VRF) instance in which the IP helper address resides.")
_CiiHelperAddressType_Type = InetAddressType
_CiiHelperAddressType_Object = MibTableColumn
ciiHelperAddressType = _CiiHelperAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 309, 1, 2, 1, 1, 2),
    _CiiHelperAddressType_Type()
)
ciiHelperAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciiHelperAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ciiHelperAddressType.setDescription("This object indicates the type of IP address indicated by the corresponding instance of ciiHelperAddress.")
_CiiHelperAddress_Type = InetAddress
_CiiHelperAddress_Object = MibTableColumn
ciiHelperAddress = _CiiHelperAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 309, 1, 2, 1, 1, 3),
    _CiiHelperAddress_Type()
)
ciiHelperAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciiHelperAddress.setStatus("current")
if mibBuilder.loadTexts:
    ciiHelperAddress.setDescription("This object indicates the IP helper address.")
_CiiHelperAddressStatus_Type = RowStatus
_CiiHelperAddressStatus_Object = MibTableColumn
ciiHelperAddressStatus = _CiiHelperAddressStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 309, 1, 2, 1, 1, 4),
    _CiiHelperAddressStatus_Type()
)
ciiHelperAddressStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiHelperAddressStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciiHelperAddressStatus.setDescription("This object specifies the status of the row. The following columns must be valid before activing the row: - ciiHelperAddressStorage An implementation must not allow an EMS/NMS to modify any column once the row has been activated.")


class _CiiHelperAddressStorage_Type(StorageType):
    """Custom type ciiHelperAddressStorage based on StorageType"""
    defaultValue = 2


_CiiHelperAddressStorage_Type.__name__ = "StorageType"
_CiiHelperAddressStorage_Object = MibTableColumn
ciiHelperAddressStorage = _CiiHelperAddressStorage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 309, 1, 2, 1, 1, 5),
    _CiiHelperAddressStorage_Type()
)
ciiHelperAddressStorage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiHelperAddressStorage.setStatus("current")
if mibBuilder.loadTexts:
    ciiHelperAddressStorage.setDescription("This object specifies the memory realization of the row.")
_CiscoIPIfMIBConform_ObjectIdentity = ObjectIdentity
ciscoIPIfMIBConform = _CiscoIPIfMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 309, 2)
)
_CiscoIPIfMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoIPIfMIBCompliances = _CiscoIPIfMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 309, 2, 1)
)
_CiscoIPIfMIBGroups_ObjectIdentity = ObjectIdentity
ciscoIPIfMIBGroups = _CiscoIPIfMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 309, 2, 2)
)

# Managed Objects groups

ciscoIPIfAddressConfigurationGroup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 309, 2, 2, 1)
)
ciscoIPIfAddressConfigurationGroup1.setObjects(
      *(("CISCO-IP-IF-MIB", "ciiIPAddressCategoryCap"),
        ("CISCO-IP-IF-MIB", "ciiIPAddressIfIndex"),
        ("CISCO-IP-IF-MIB", "ciiIPAddressPrefixLength"),
        ("CISCO-IP-IF-MIB", "ciiIPAddressCategory"),
        ("CISCO-IP-IF-MIB", "ciiIPAddressStatus"))
)
if mibBuilder.loadTexts:
    ciscoIPIfAddressConfigurationGroup1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIPIfAddressConfigurationGroup1.setDescription("A collection of objects for the address configuration of interfaces.")

ciscoIPIfAddressConfigurationGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 309, 2, 2, 2)
)
ciscoIPIfAddressConfigurationGroup2.setObjects(
    ("CISCO-IP-IF-MIB", "ciiIPAddressBroadcast")
)
if mibBuilder.loadTexts:
    ciscoIPIfAddressConfigurationGroup2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIPIfAddressConfigurationGroup2.setDescription("A collection of objects for the broadcast address configuration of interfaces.")

ciscoIPIfAddressConfigurationGroup3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 309, 2, 2, 3)
)
ciscoIPIfAddressConfigurationGroup3.setObjects(
      *(("CISCO-IP-IF-MIB", "ciiIPAddressCategoryCap"),
        ("CISCO-IP-IF-MIB", "ciiIPIfAddressPrefixLength"),
        ("CISCO-IP-IF-MIB", "ciiIPIfAddressCategory"),
        ("CISCO-IP-IF-MIB", "ciiIPIfAddressStatus"))
)
if mibBuilder.loadTexts:
    ciscoIPIfAddressConfigurationGroup3.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIPIfAddressConfigurationGroup3.setDescription("A collection of objects for the address configuration of interfaces.")

ciscoIPIfAddressConfigurationGroup4 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 309, 2, 2, 4)
)
ciscoIPIfAddressConfigurationGroup4.setObjects(
    ("CISCO-IP-IF-MIB", "ciiIPIfAddressBroadcast")
)
if mibBuilder.loadTexts:
    ciscoIPIfAddressConfigurationGroup4.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIPIfAddressConfigurationGroup4.setDescription("A collection of objects for the broadcast address configuration of interfaces.")

ciiHelperAddressGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 309, 2, 2, 5)
)
ciiHelperAddressGroup.setObjects(
      *(("CISCO-IP-IF-MIB", "ciiHelperAddressStatus"),
        ("CISCO-IP-IF-MIB", "ciiHelperAddressStorage"))
)
if mibBuilder.loadTexts:
    ciiHelperAddressGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciiHelperAddressGroup.setDescription("A collection of objects describing IP helper addresses associated with interfaces.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoIPIfMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 309, 2, 1, 1)
)
ciscoIPIfMIBCompliance.setObjects(
      *(("CISCO-IP-IF-MIB", "ciscoIPIfAddressConfigurationGroup1"),
        ("CISCO-IP-IF-MIB", "ciscoIPIfAddressConfigurationGroup2"))
)
if mibBuilder.loadTexts:
    ciscoIPIfMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoIPIfMIBCompliance.setDescription("The compliance statement for the CISCO-IP-IF-MIB. OBJECT ciiIPAddressType SYNTAX INTEGER { ipv4(1) } DESCRIPTION An implementation is only required to support IPv4 addresses. OBJECT ciiIPAddress SYNTAX InetAddress (SIZE(4)) DESCRIPTION An implementation is only required to support IPv4 addresses.")

ciscoIPIfMIBCompliance1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 309, 2, 1, 2)
)
ciscoIPIfMIBCompliance1.setObjects(
      *(("CISCO-IP-IF-MIB", "ciscoIPIfAddressConfigurationGroup1"),
        ("CISCO-IP-IF-MIB", "ciscoIPIfAddressConfigurationGroup2"),
        ("CISCO-IP-IF-MIB", "ciscoIPIfAddressConfigurationGroup3"),
        ("CISCO-IP-IF-MIB", "ciscoIPIfAddressConfigurationGroup4"))
)
if mibBuilder.loadTexts:
    ciscoIPIfMIBCompliance1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoIPIfMIBCompliance1.setDescription("The compliance statement for the CISCO-IP-IF-MIB. OBJECT ciiIPAddressType SYNTAX INTEGER { ipv4(1) } DESCRIPTION An implementation is only required to support IPv4 addresses. OBJECT ciiIPAddress SYNTAX InetAddress (SIZE(4)) DESCRIPTION An implementation is only required to support IPv4 addresses.")

ciscoIPIfMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 309, 2, 1, 3)
)
ciscoIPIfMIBCompliance2.setObjects(
      *(("CISCO-IP-IF-MIB", "ciscoIPIfAddressConfigurationGroup1"),
        ("CISCO-IP-IF-MIB", "ciscoIPIfAddressConfigurationGroup2"),
        ("CISCO-IP-IF-MIB", "ciscoIPIfAddressConfigurationGroup3"),
        ("CISCO-IP-IF-MIB", "ciscoIPIfAddressConfigurationGroup4"),
        ("CISCO-IP-IF-MIB", "ciiHelperAddressGroup"))
)
if mibBuilder.loadTexts:
    ciscoIPIfMIBCompliance2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIPIfMIBCompliance2.setDescription("The compliance statement for the CISCO-IP-IF-MIB. OBJECT ciiIPAddressType SYNTAX INTEGER { ipv4(1) } DESCRIPTION An implementation is only required to support IPv4 addresses. OBJECT ciiIPAddress SYNTAX InetAddress (SIZE(4)) DESCRIPTION An implementation is only required to support IPv4 addresses.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IP-IF-MIB",
    **{"IpAddressCatagory": IpAddressCatagory,
       "ciscoIPIfMIB": ciscoIPIfMIB,
       "ciscoIPIfMIBNotifs": ciscoIPIfMIBNotifs,
       "ciiIPIfNotifications": ciiIPIfNotifications,
       "ciscoIPIfMIBObjects": ciscoIPIfMIBObjects,
       "ciiIPAddressConfiguration": ciiIPAddressConfiguration,
       "ciiIPAddressCategoryCap": ciiIPAddressCategoryCap,
       "ciiIPAddressTable": ciiIPAddressTable,
       "ciiIPAddressEntry": ciiIPAddressEntry,
       "ciiIPAddressType": ciiIPAddressType,
       "ciiIPAddress": ciiIPAddress,
       "ciiIPAddressIfIndex": ciiIPAddressIfIndex,
       "ciiIPAddressPrefixLength": ciiIPAddressPrefixLength,
       "ciiIPAddressBroadcast": ciiIPAddressBroadcast,
       "ciiIPAddressCategory": ciiIPAddressCategory,
       "ciiIPAddressStatus": ciiIPAddressStatus,
       "ciiIPIfAddressTable": ciiIPIfAddressTable,
       "ciiIPIfAddressEntry": ciiIPIfAddressEntry,
       "ciiIPIfAddressPrefixLength": ciiIPIfAddressPrefixLength,
       "ciiIPIfAddressBroadcast": ciiIPIfAddressBroadcast,
       "ciiIPIfAddressCategory": ciiIPIfAddressCategory,
       "ciiIPIfAddressStatus": ciiIPIfAddressStatus,
       "ciiHelperAddressConfiguration": ciiHelperAddressConfiguration,
       "ciiHelperAddressTable": ciiHelperAddressTable,
       "ciiHelperAddressEntry": ciiHelperAddressEntry,
       "ciiHelperAddressVrf": ciiHelperAddressVrf,
       "ciiHelperAddressType": ciiHelperAddressType,
       "ciiHelperAddress": ciiHelperAddress,
       "ciiHelperAddressStatus": ciiHelperAddressStatus,
       "ciiHelperAddressStorage": ciiHelperAddressStorage,
       "ciscoIPIfMIBConform": ciscoIPIfMIBConform,
       "ciscoIPIfMIBCompliances": ciscoIPIfMIBCompliances,
       "ciscoIPIfMIBCompliance": ciscoIPIfMIBCompliance,
       "ciscoIPIfMIBCompliance1": ciscoIPIfMIBCompliance1,
       "ciscoIPIfMIBCompliance2": ciscoIPIfMIBCompliance2,
       "ciscoIPIfMIBGroups": ciscoIPIfMIBGroups,
       "ciscoIPIfAddressConfigurationGroup1": ciscoIPIfAddressConfigurationGroup1,
       "ciscoIPIfAddressConfigurationGroup2": ciscoIPIfAddressConfigurationGroup2,
       "ciscoIPIfAddressConfigurationGroup3": ciscoIPIfAddressConfigurationGroup3,
       "ciscoIPIfAddressConfigurationGroup4": ciscoIPIfAddressConfigurationGroup4,
       "ciiHelperAddressGroup": ciiHelperAddressGroup}
)
