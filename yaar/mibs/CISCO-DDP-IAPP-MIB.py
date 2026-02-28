# SNMP MIB module (CISCO-DDP-IAPP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-DDP-IAPP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:11:26 2026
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

(CiscoPort,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoPort")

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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoDdpIappMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 277)
)
if mibBuilder.loadTexts:
    ciscoDdpIappMIB.setRevisions(
        ("2002-07-31 00:00",
         "2002-07-17 00:00",
         "2002-03-19 00:00",
         "2002-03-07 00:00",
         "2001-09-28 00:00")
    )
if mibBuilder.loadTexts:
    ciscoDdpIappMIB.setLastUpdated("200207310000Z")
if mibBuilder.loadTexts:
    ciscoDdpIappMIB.setOrganization("Cisco System Inc.")
if mibBuilder.loadTexts:
    ciscoDdpIappMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 West Tasman Drive, San Jose CA 95134-1706. USA Tel: +1 800 553-NETS E-mail: cs-dot11@cisco.com")
if mibBuilder.loadTexts:
    ciscoDdpIappMIB.setDescription("This MIB module describes the management support for the Inter-Access Point Protocol (IAPP). IAPP is a Cisco propriety Data Delivery Protocol (DDP), and the protocol defines the function and frame formats for communication between IEEE 802.11 Standard wireless LAN stations, i.e. access point (AP), work-group bridge, and repeater. The IAPP supports wireless station LAN attachment, client roaming, association management, and diagnostic services.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoDdpIappMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoDdpIappMIBNotifications = _CiscoDdpIappMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 277, 0)
)
_CiscoDdpIappMIBObjects_ObjectIdentity = ObjectIdentity
ciscoDdpIappMIBObjects = _CiscoDdpIappMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 277, 1)
)
_CDdpIappGlobalConfig_ObjectIdentity = ObjectIdentity
cDdpIappGlobalConfig = _CDdpIappGlobalConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 277, 1, 1)
)
_CDdpIappMcastIpAddrType_Type = InetAddressType
_CDdpIappMcastIpAddrType_Object = MibScalar
cDdpIappMcastIpAddrType = _CDdpIappMcastIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 277, 1, 1, 1),
    _CDdpIappMcastIpAddrType_Type()
)
cDdpIappMcastIpAddrType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cDdpIappMcastIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cDdpIappMcastIpAddrType.setDescription("Represents the type of address stored in cDdpIappMcastIpAddr.")


class _CDdpIappMcastIpAddr_Type(InetAddress):
    """Custom type cDdpIappMcastIpAddr based on InetAddress"""
    defaultHexValue = "e0000128"


_CDdpIappMcastIpAddr_Type.__name__ = "InetAddress"
_CDdpIappMcastIpAddr_Object = MibScalar
cDdpIappMcastIpAddr = _CDdpIappMcastIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 277, 1, 1, 2),
    _CDdpIappMcastIpAddr_Type()
)
cDdpIappMcastIpAddr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cDdpIappMcastIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    cDdpIappMcastIpAddr.setDescription("Multicast IP network address over which applicable IAPP packets are exchanged between stations.")


class _CDdpIappPort_Type(CiscoPort):
    """Custom type cDdpIappPort based on CiscoPort"""
    defaultValue = 2887


_CDdpIappPort_Type.__name__ = "CiscoPort"
_CDdpIappPort_Object = MibScalar
cDdpIappPort = _CDdpIappPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 277, 1, 1, 3),
    _CDdpIappPort_Type()
)
cDdpIappPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDdpIappPort.setStatus("current")
if mibBuilder.loadTexts:
    cDdpIappPort.setDescription("UPD port identifier through which applicable IAPP packets are exchanged between stations.")


class _CDdpIappRogueApNotifEnabled_Type(TruthValue):
    """Custom type cDdpIappRogueApNotifEnabled based on TruthValue"""
    defaultValue = 2


_CDdpIappRogueApNotifEnabled_Type.__name__ = "TruthValue"
_CDdpIappRogueApNotifEnabled_Object = MibScalar
cDdpIappRogueApNotifEnabled = _CDdpIappRogueApNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 277, 1, 1, 4),
    _CDdpIappRogueApNotifEnabled_Type()
)
cDdpIappRogueApNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cDdpIappRogueApNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cDdpIappRogueApNotifEnabled.setDescription("Indicates whether rogue access point notifications including cDdpIappLastRogueApNotif notification will or will not be sent by the agent when a rogue access point is detected. If it is true(1), notifications will be sent. If it is false(2), notifications will not be sent.")
_CDdpIappRogueApInfo_ObjectIdentity = ObjectIdentity
cDdpIappRogueApInfo = _CDdpIappRogueApInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 277, 1, 2)
)


class _CDdpIappLastRogueApMacAddr_Type(MacAddress):
    """Custom type cDdpIappLastRogueApMacAddr based on MacAddress"""
    defaultHexValue = "000000000000"


_CDdpIappLastRogueApMacAddr_Type.__name__ = "MacAddress"
_CDdpIappLastRogueApMacAddr_Object = MibScalar
cDdpIappLastRogueApMacAddr = _CDdpIappLastRogueApMacAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 277, 1, 2, 1),
    _CDdpIappLastRogueApMacAddr_Type()
)
cDdpIappLastRogueApMacAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDdpIappLastRogueApMacAddr.setStatus("current")
if mibBuilder.loadTexts:
    cDdpIappLastRogueApMacAddr.setDescription("This is the MAC address of the last detected rogue access point for this device. The value is zero if there has not been any rogue access point detected since system reload.")
_CiscoDdpIappMIBConformance_ObjectIdentity = ObjectIdentity
ciscoDdpIappMIBConformance = _CiscoDdpIappMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 277, 2)
)
_CiscoDdpIappMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoDdpIappMIBCompliances = _CiscoDdpIappMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 277, 2, 1)
)
_CiscoDdpIappMIBGroups_ObjectIdentity = ObjectIdentity
ciscoDdpIappMIBGroups = _CiscoDdpIappMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 277, 2, 2)
)

# Managed Objects groups

ciscoDdpIappConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 277, 2, 2, 1)
)
ciscoDdpIappConfigGroup.setObjects(
      *(("CISCO-DDP-IAPP-MIB", "cDdpIappMcastIpAddrType"),
        ("CISCO-DDP-IAPP-MIB", "cDdpIappMcastIpAddr"),
        ("CISCO-DDP-IAPP-MIB", "cDdpIappPort"),
        ("CISCO-DDP-IAPP-MIB", "cDdpIappRogueApNotifEnabled"))
)
if mibBuilder.loadTexts:
    ciscoDdpIappConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDdpIappConfigGroup.setDescription("Configurations to support operation of the IAPP protocols and subsystem.")

ciscoDdpIappRogueApInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 277, 2, 2, 2)
)
ciscoDdpIappRogueApInfoGroup.setObjects(
    ("CISCO-DDP-IAPP-MIB", "cDdpIappLastRogueApMacAddr")
)
if mibBuilder.loadTexts:
    ciscoDdpIappRogueApInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDdpIappRogueApInfoGroup.setDescription("Rogue AP information from the operation of the IAPP subsystem.")


# Notification objects

cDdpIappLastRogueApNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 277, 0, 1)
)
cDdpIappLastRogueApNotif.setObjects(
    ("CISCO-DDP-IAPP-MIB", "cDdpIappLastRogueApMacAddr")
)
if mibBuilder.loadTexts:
    cDdpIappLastRogueApNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cDdpIappLastRogueApNotif.setDescription("This notification will be sent when a rogue access point is detected, that is the object value of cDdpIappLastRogueApMacAddr had changed. The cDdpIappLastRogueApMacAddr specify the latest rogue access point MAC address. The sending of notifications can be enabled or disabled via the cDdpIappRogueApNotifEnabled object.")


# Notifications groups

ciscoDdpIappNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 277, 2, 2, 3)
)
ciscoDdpIappNotificationGroup.setObjects(
    ("CISCO-DDP-IAPP-MIB", "cDdpIappLastRogueApNotif")
)
if mibBuilder.loadTexts:
    ciscoDdpIappNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDdpIappNotificationGroup.setDescription("This is the notification group for the CISCO-DDP-IAPP-MIB.")


# Agent capabilities


# Module compliance

ciscoDdpIappCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 277, 2, 1, 1)
)
ciscoDdpIappCompliance.setObjects(
      *(("CISCO-DDP-IAPP-MIB", "ciscoDdpIappConfigGroup"),
        ("CISCO-DDP-IAPP-MIB", "ciscoDdpIappRogueApInfoGroup"),
        ("CISCO-DDP-IAPP-MIB", "ciscoDdpIappNotificationGroup"))
)
if mibBuilder.loadTexts:
    ciscoDdpIappCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDdpIappCompliance.setDescription("The compliance statement for entities implementing the CISCO-DDP-IAPP-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-DDP-IAPP-MIB",
    **{"ciscoDdpIappMIB": ciscoDdpIappMIB,
       "ciscoDdpIappMIBNotifications": ciscoDdpIappMIBNotifications,
       "cDdpIappLastRogueApNotif": cDdpIappLastRogueApNotif,
       "ciscoDdpIappMIBObjects": ciscoDdpIappMIBObjects,
       "cDdpIappGlobalConfig": cDdpIappGlobalConfig,
       "cDdpIappMcastIpAddrType": cDdpIappMcastIpAddrType,
       "cDdpIappMcastIpAddr": cDdpIappMcastIpAddr,
       "cDdpIappPort": cDdpIappPort,
       "cDdpIappRogueApNotifEnabled": cDdpIappRogueApNotifEnabled,
       "cDdpIappRogueApInfo": cDdpIappRogueApInfo,
       "cDdpIappLastRogueApMacAddr": cDdpIappLastRogueApMacAddr,
       "ciscoDdpIappMIBConformance": ciscoDdpIappMIBConformance,
       "ciscoDdpIappMIBCompliances": ciscoDdpIappMIBCompliances,
       "ciscoDdpIappCompliance": ciscoDdpIappCompliance,
       "ciscoDdpIappMIBGroups": ciscoDdpIappMIBGroups,
       "ciscoDdpIappConfigGroup": ciscoDdpIappConfigGroup,
       "ciscoDdpIappRogueApInfoGroup": ciscoDdpIappRogueApInfoGroup,
       "ciscoDdpIappNotificationGroup": ciscoDdpIappNotificationGroup}
)
