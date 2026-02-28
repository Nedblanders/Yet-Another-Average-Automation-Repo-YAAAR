# SNMP MIB module (CISCO-TBRIDGE-DEV-IF-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-TBRIDGE-DEV-IF-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:08:31 2026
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

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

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

ciscoTBridgeDevIfMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 269)
)
if mibBuilder.loadTexts:
    ciscoTBridgeDevIfMIB.setRevisions(
        ("2002-04-03 00:01",)
    )
if mibBuilder.loadTexts:
    ciscoTBridgeDevIfMIB.setLastUpdated("200204030001Z")
if mibBuilder.loadTexts:
    ciscoTBridgeDevIfMIB.setOrganization("Cisco System Inc.")
if mibBuilder.loadTexts:
    ciscoTBridgeDevIfMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 West Tasman Drive, San Jose CA 95134-1706. USA Tel: +1 800 553-NETS E-mail: cs-dot11@cisco.com")
if mibBuilder.loadTexts:
    ciscoTBridgeDevIfMIB.setDescription("This MIB module provides network management support for configuration and status information of devices supporting transparent bridging functions.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoTBridgeDevIfMIBObjects_ObjectIdentity = ObjectIdentity
ciscoTBridgeDevIfMIBObjects = _CiscoTBridgeDevIfMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 269, 1)
)
_CtbrDevInterface_ObjectIdentity = ObjectIdentity
ctbrDevInterface = _CtbrDevInterface_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 269, 1, 1)
)
_CtbrDevInterfaceTable_Object = MibTable
ctbrDevInterfaceTable = _CtbrDevInterfaceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 269, 1, 1, 1)
)
if mibBuilder.loadTexts:
    ctbrDevInterfaceTable.setStatus("current")
if mibBuilder.loadTexts:
    ctbrDevInterfaceTable.setDescription("This table provides configuration and information of the device interfaces supporting transparent bridging. This table has a sparse dependent relationship with the ifTable.")
_CtbrDevInterfaceEntry_Object = MibTableRow
ctbrDevInterfaceEntry = _CtbrDevInterfaceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 269, 1, 1, 1, 1)
)
ctbrDevInterfaceEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    ctbrDevInterfaceEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctbrDevInterfaceEntry.setDescription("Each entry provides MAC and IP address related configuration information of an interface.")
_CtbrDefaultPhyAddress_Type = MacAddress
_CtbrDefaultPhyAddress_Object = MibTableColumn
ctbrDefaultPhyAddress = _CtbrDefaultPhyAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 269, 1, 1, 1, 1, 1),
    _CtbrDefaultPhyAddress_Type()
)
ctbrDefaultPhyAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctbrDefaultPhyAddress.setStatus("current")
if mibBuilder.loadTexts:
    ctbrDefaultPhyAddress.setDescription("The default, factory-assigned MAC address of the interface. Guaranteed to be unique across all IEEE 802 devices.")
_CtbrPhyAddress_Type = MacAddress
_CtbrPhyAddress_Object = MibTableColumn
ctbrPhyAddress = _CtbrPhyAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 269, 1, 1, 1, 1, 2),
    _CtbrPhyAddress_Type()
)
ctbrPhyAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctbrPhyAddress.setStatus("current")
if mibBuilder.loadTexts:
    ctbrPhyAddress.setDescription("The MAC address to be used by the interface. If ctbrDefaultPhyAddress is used, this is '00:00:00:00:00:00'.")
_CtbrDefaultIpAddrType_Type = InetAddressType
_CtbrDefaultIpAddrType_Object = MibTableColumn
ctbrDefaultIpAddrType = _CtbrDefaultIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 269, 1, 1, 1, 1, 3),
    _CtbrDefaultIpAddrType_Type()
)
ctbrDefaultIpAddrType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctbrDefaultIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ctbrDefaultIpAddrType.setDescription("The IP address type of the ctbrDefaultIpAddress object.")
_CtbrDefaultIpAddress_Type = InetAddress
_CtbrDefaultIpAddress_Object = MibTableColumn
ctbrDefaultIpAddress = _CtbrDefaultIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 269, 1, 1, 1, 1, 4),
    _CtbrDefaultIpAddress_Type()
)
ctbrDefaultIpAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctbrDefaultIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    ctbrDefaultIpAddress.setDescription("The default IP address of the interface. If BOOTP or DHCP is enabled, this may be overridden by the BOOTP or DHCP server.")
_CtbrDefaultIpMaskType_Type = InetAddressType
_CtbrDefaultIpMaskType_Object = MibTableColumn
ctbrDefaultIpMaskType = _CtbrDefaultIpMaskType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 269, 1, 1, 1, 1, 5),
    _CtbrDefaultIpMaskType_Type()
)
ctbrDefaultIpMaskType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctbrDefaultIpMaskType.setStatus("current")
if mibBuilder.loadTexts:
    ctbrDefaultIpMaskType.setDescription("The IP address type of the ctbrDefaultIpMask object.")
_CtbrDefaultIpMask_Type = InetAddress
_CtbrDefaultIpMask_Object = MibTableColumn
ctbrDefaultIpMask = _CtbrDefaultIpMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 269, 1, 1, 1, 1, 6),
    _CtbrDefaultIpMask_Type()
)
ctbrDefaultIpMask.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctbrDefaultIpMask.setStatus("current")
if mibBuilder.loadTexts:
    ctbrDefaultIpMask.setDescription("The default IP netmask of the interface. If BOOTP or DHCP is enabled, this may be overridden by the BOOTP or DHCP server.")
_CtbrIpAddressType_Type = InetAddressType
_CtbrIpAddressType_Object = MibTableColumn
ctbrIpAddressType = _CtbrIpAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 269, 1, 1, 1, 1, 7),
    _CtbrIpAddressType_Type()
)
ctbrIpAddressType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctbrIpAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ctbrIpAddressType.setDescription("The IP address type of the ctbrIpAddress object.")
_CtbrIpAddress_Type = InetAddress
_CtbrIpAddress_Object = MibTableColumn
ctbrIpAddress = _CtbrIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 269, 1, 1, 1, 1, 8),
    _CtbrIpAddress_Type()
)
ctbrIpAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctbrIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    ctbrIpAddress.setDescription("The IP address currently in use by the interface.")
_CtbrIpMaskType_Type = InetAddressType
_CtbrIpMaskType_Object = MibTableColumn
ctbrIpMaskType = _CtbrIpMaskType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 269, 1, 1, 1, 1, 9),
    _CtbrIpMaskType_Type()
)
ctbrIpMaskType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctbrIpMaskType.setStatus("current")
if mibBuilder.loadTexts:
    ctbrIpMaskType.setDescription("The IP address type of the ctbrIpMask object.")
_CtbrIpMask_Type = InetAddress
_CtbrIpMask_Object = MibTableColumn
ctbrIpMask = _CtbrIpMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 269, 1, 1, 1, 1, 10),
    _CtbrIpMask_Type()
)
ctbrIpMask.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctbrIpMask.setStatus("current")
if mibBuilder.loadTexts:
    ctbrIpMask.setDescription("The IP netmask currently in use by the interface.")
_CtbrMSDUMaxLength_Type = Unsigned32
_CtbrMSDUMaxLength_Object = MibTableColumn
ctbrMSDUMaxLength = _CtbrMSDUMaxLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 269, 1, 1, 1, 1, 11),
    _CtbrMSDUMaxLength_Type()
)
ctbrMSDUMaxLength.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctbrMSDUMaxLength.setStatus("current")
if mibBuilder.loadTexts:
    ctbrMSDUMaxLength.setDescription("Maximum length of the data portion of a packet for this particular interface. This is the maximum MAC Service Data Unit length, which is greater than or equal to ifMtu, depending on the configured MAC-level encapsulation.")
_CiscoTBridgeDevIfMIBConformance_ObjectIdentity = ObjectIdentity
ciscoTBridgeDevIfMIBConformance = _CiscoTBridgeDevIfMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 269, 2)
)
_CiscoTBridgeDevIfMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoTBridgeDevIfMIBCompliances = _CiscoTBridgeDevIfMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 269, 2, 1)
)
_CiscoTBridgeDevIfMIBGroups_ObjectIdentity = ObjectIdentity
ciscoTBridgeDevIfMIBGroups = _CiscoTBridgeDevIfMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 269, 2, 2)
)

# Managed Objects groups

ctbrDevIfConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 269, 2, 2, 1)
)
ctbrDevIfConfigGroup.setObjects(
      *(("CISCO-TBRIDGE-DEV-IF-MIB", "ctbrDefaultPhyAddress"),
        ("CISCO-TBRIDGE-DEV-IF-MIB", "ctbrPhyAddress"),
        ("CISCO-TBRIDGE-DEV-IF-MIB", "ctbrDefaultIpAddrType"),
        ("CISCO-TBRIDGE-DEV-IF-MIB", "ctbrDefaultIpAddress"),
        ("CISCO-TBRIDGE-DEV-IF-MIB", "ctbrDefaultIpMaskType"),
        ("CISCO-TBRIDGE-DEV-IF-MIB", "ctbrDefaultIpMask"),
        ("CISCO-TBRIDGE-DEV-IF-MIB", "ctbrIpAddressType"),
        ("CISCO-TBRIDGE-DEV-IF-MIB", "ctbrIpAddress"),
        ("CISCO-TBRIDGE-DEV-IF-MIB", "ctbrIpMaskType"),
        ("CISCO-TBRIDGE-DEV-IF-MIB", "ctbrIpMask"),
        ("CISCO-TBRIDGE-DEV-IF-MIB", "ctbrMSDUMaxLength"))
)
if mibBuilder.loadTexts:
    ctbrDevIfConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ctbrDevIfConfigGroup.setDescription("Information to support configuration of network interfaces.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoTBridgeDevIfCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 269, 2, 1, 1)
)
ciscoTBridgeDevIfCompliance.setObjects(
    ("CISCO-TBRIDGE-DEV-IF-MIB", "ctbrDevIfConfigGroup")
)
if mibBuilder.loadTexts:
    ciscoTBridgeDevIfCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTBridgeDevIfCompliance.setDescription("The compliance statement for the interface configuration ctbrDevIfConfigGroup.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-TBRIDGE-DEV-IF-MIB",
    **{"ciscoTBridgeDevIfMIB": ciscoTBridgeDevIfMIB,
       "ciscoTBridgeDevIfMIBObjects": ciscoTBridgeDevIfMIBObjects,
       "ctbrDevInterface": ctbrDevInterface,
       "ctbrDevInterfaceTable": ctbrDevInterfaceTable,
       "ctbrDevInterfaceEntry": ctbrDevInterfaceEntry,
       "ctbrDefaultPhyAddress": ctbrDefaultPhyAddress,
       "ctbrPhyAddress": ctbrPhyAddress,
       "ctbrDefaultIpAddrType": ctbrDefaultIpAddrType,
       "ctbrDefaultIpAddress": ctbrDefaultIpAddress,
       "ctbrDefaultIpMaskType": ctbrDefaultIpMaskType,
       "ctbrDefaultIpMask": ctbrDefaultIpMask,
       "ctbrIpAddressType": ctbrIpAddressType,
       "ctbrIpAddress": ctbrIpAddress,
       "ctbrIpMaskType": ctbrIpMaskType,
       "ctbrIpMask": ctbrIpMask,
       "ctbrMSDUMaxLength": ctbrMSDUMaxLength,
       "ciscoTBridgeDevIfMIBConformance": ciscoTBridgeDevIfMIBConformance,
       "ciscoTBridgeDevIfMIBCompliances": ciscoTBridgeDevIfMIBCompliances,
       "ciscoTBridgeDevIfCompliance": ciscoTBridgeDevIfCompliance,
       "ciscoTBridgeDevIfMIBGroups": ciscoTBridgeDevIfMIBGroups,
       "ctbrDevIfConfigGroup": ctbrDevIfConfigGroup}
)
