# SNMP MIB module (CISCO-TCPOFFLOAD-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-TCPOFFLOAD-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:08:58 2026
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

(cipCardDtrBrdIndex,
 cipCardEntryIndex,
 cipCardSubChannelIndex) = mibBuilder.importSymbols(
    "CISCO-CHANNEL-MIB",
    "cipCardDtrBrdIndex",
    "cipCardEntryIndex",
    "cipCardSubChannelIndex")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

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

ciscoTcpOffloadMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 31)
)
if mibBuilder.loadTexts:
    ciscoTcpOffloadMIB.setRevisions(
        ("1998-01-06 00:00",
         "1995-04-27 00:00")
    )
if mibBuilder.loadTexts:
    ciscoTcpOffloadMIB.setLastUpdated("9503300000Z")
if mibBuilder.loadTexts:
    ciscoTcpOffloadMIB.setOrganization("cisco IBM engineering Working Group")
if mibBuilder.loadTexts:
    ciscoTcpOffloadMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoTcpOffloadMIB.setDescription("This is the MIB module for objects used to manage the cisco tcp offload feature. The IBM mainframe (host) supports TCP/IP. As a way to save cycles on the host, the TCP/IP stack can be run on the 3172. This offloads the host from the protocol processing and is known as TCP-OFFLOAD. This mib identifies the manageable objects for the TCP-OFFLOAD feature in the Cisco router.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_TcpOffloadObjects_ObjectIdentity = ObjectIdentity
tcpOffloadObjects = _TcpOffloadObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 31, 1)
)
_CipCardOffloadConfig_ObjectIdentity = ObjectIdentity
cipCardOffloadConfig = _CipCardOffloadConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 31, 1, 1)
)
_CipCardOffloadConfigTable_Object = MibTable
cipCardOffloadConfigTable = _CipCardOffloadConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 31, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cipCardOffloadConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cipCardOffloadConfigTable.setDescription("This table contains configuration information for the TCP offload feature on the CMCC card. Changing these parameters will take effect immediately. The management station can create an entry in this table by setting the appropriate value in cipCardOffloadConfigRowStatus. All the objects in this table must be supplied for a successful create/set. ")
_CipCardOffloadConfigEntry_Object = MibTableRow
cipCardOffloadConfigEntry = _CipCardOffloadConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 31, 1, 1, 1, 1)
)
cipCardOffloadConfigEntry.setIndexNames(
    (0, "CISCO-CHANNEL-MIB", "cipCardEntryIndex"),
    (0, "CISCO-CHANNEL-MIB", "cipCardDtrBrdIndex"),
    (0, "CISCO-CHANNEL-MIB", "cipCardSubChannelIndex"),
)
if mibBuilder.loadTexts:
    cipCardOffloadConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipCardOffloadConfigEntry.setDescription("A list of OFFLOAD configuration values.")


class _CipCardOffloadConfigPath_Type(OctetString):
    """Custom type cipCardOffloadConfigPath based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(2, 2),
    )
    fixed_length = 2


_CipCardOffloadConfigPath_Type.__name__ = "OctetString"
_CipCardOffloadConfigPath_Object = MibTableColumn
cipCardOffloadConfigPath = _CipCardOffloadConfigPath_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 31, 1, 1, 1, 1, 1),
    _CipCardOffloadConfigPath_Type()
)
cipCardOffloadConfigPath.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipCardOffloadConfigPath.setStatus("current")
if mibBuilder.loadTexts:
    cipCardOffloadConfigPath.setDescription("Hex path identifier for the escon director switch port containing the fiber from the channel on the host to which this CMCC CLAW task connects. This is a concatenation of the switch port number, the channel logical address (used by the host to associate an logical partition (LPAR) with the control unit), and the control unit logical address (address of a logical control unit used by the host to associate a group of physical devices). For a directly connected channel, the switch port number is usually 01.")


class _CipCardOffloadConfigDevice_Type(OctetString):
    """Custom type cipCardOffloadConfigDevice based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(2, 2),
    )
    fixed_length = 2


_CipCardOffloadConfigDevice_Type.__name__ = "OctetString"
_CipCardOffloadConfigDevice_Object = MibTableColumn
cipCardOffloadConfigDevice = _CipCardOffloadConfigDevice_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 31, 1, 1, 1, 1, 2),
    _CipCardOffloadConfigDevice_Type()
)
cipCardOffloadConfigDevice.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipCardOffloadConfigDevice.setStatus("current")
if mibBuilder.loadTexts:
    cipCardOffloadConfigDevice.setDescription("Two digit hex device address for the device the SNA host will use to communicate with the offload task on the CMCC. The address must be even.")
_CipCardOffloadConfigIpAddr_Type = IpAddress
_CipCardOffloadConfigIpAddr_Object = MibTableColumn
cipCardOffloadConfigIpAddr = _CipCardOffloadConfigIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 31, 1, 1, 1, 1, 3),
    _CipCardOffloadConfigIpAddr_Type()
)
cipCardOffloadConfigIpAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipCardOffloadConfigIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    cipCardOffloadConfigIpAddr.setDescription("IP address of the host application for the offload task as specified in the HOME statement of the PROFILE TCPIP.")


class _CipCardOffloadConfigHostName_Type(DisplayString):
    """Custom type cipCardOffloadConfigHostName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 10),
    )


_CipCardOffloadConfigHostName_Type.__name__ = "DisplayString"
_CipCardOffloadConfigHostName_Object = MibTableColumn
cipCardOffloadConfigHostName = _CipCardOffloadConfigHostName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 31, 1, 1, 1, 1, 4),
    _CipCardOffloadConfigHostName_Type()
)
cipCardOffloadConfigHostName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipCardOffloadConfigHostName.setStatus("current")
if mibBuilder.loadTexts:
    cipCardOffloadConfigHostName.setDescription("Host name parameter as specified in the DEVICE statement of the PROFILE TCPIP.")


class _CipCardOffloadConfigRouterName_Type(DisplayString):
    """Custom type cipCardOffloadConfigRouterName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 10),
    )


_CipCardOffloadConfigRouterName_Type.__name__ = "DisplayString"
_CipCardOffloadConfigRouterName_Object = MibTableColumn
cipCardOffloadConfigRouterName = _CipCardOffloadConfigRouterName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 31, 1, 1, 1, 1, 5),
    _CipCardOffloadConfigRouterName_Type()
)
cipCardOffloadConfigRouterName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipCardOffloadConfigRouterName.setStatus("current")
if mibBuilder.loadTexts:
    cipCardOffloadConfigRouterName.setDescription("Workstation name parameter as specified in the DEVICE statement of the mainframe PROFILE TCPIP.")


class _CipCardOffloadConfigLinkHostAppl_Type(DisplayString):
    """Custom type cipCardOffloadConfigLinkHostAppl based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 10),
    )


_CipCardOffloadConfigLinkHostAppl_Type.__name__ = "DisplayString"
_CipCardOffloadConfigLinkHostAppl_Object = MibTableColumn
cipCardOffloadConfigLinkHostAppl = _CipCardOffloadConfigLinkHostAppl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 31, 1, 1, 1, 1, 6),
    _CipCardOffloadConfigLinkHostAppl_Type()
)
cipCardOffloadConfigLinkHostAppl.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipCardOffloadConfigLinkHostAppl.setStatus("current")
if mibBuilder.loadTexts:
    cipCardOffloadConfigLinkHostAppl.setDescription("Name of the application providing the IP link services, as specified in the mainframe configuration.")


class _CipCardOffloadConfigLinkRouterAppl_Type(DisplayString):
    """Custom type cipCardOffloadConfigLinkRouterAppl based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 10),
    )


_CipCardOffloadConfigLinkRouterAppl_Type.__name__ = "DisplayString"
_CipCardOffloadConfigLinkRouterAppl_Object = MibTableColumn
cipCardOffloadConfigLinkRouterAppl = _CipCardOffloadConfigLinkRouterAppl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 31, 1, 1, 1, 1, 7),
    _CipCardOffloadConfigLinkRouterAppl_Type()
)
cipCardOffloadConfigLinkRouterAppl.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipCardOffloadConfigLinkRouterAppl.setStatus("current")
if mibBuilder.loadTexts:
    cipCardOffloadConfigLinkRouterAppl.setDescription("Name of the router application providing the IP link services, as specified in the mainframe configuration.")


class _CipCardOffloadConfigAPIHostAppl_Type(DisplayString):
    """Custom type cipCardOffloadConfigAPIHostAppl based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 10),
    )


_CipCardOffloadConfigAPIHostAppl_Type.__name__ = "DisplayString"
_CipCardOffloadConfigAPIHostAppl_Object = MibTableColumn
cipCardOffloadConfigAPIHostAppl = _CipCardOffloadConfigAPIHostAppl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 31, 1, 1, 1, 1, 8),
    _CipCardOffloadConfigAPIHostAppl_Type()
)
cipCardOffloadConfigAPIHostAppl.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipCardOffloadConfigAPIHostAppl.setStatus("current")
if mibBuilder.loadTexts:
    cipCardOffloadConfigAPIHostAppl.setDescription("Name of the mainframe application providing the API services, as specified in the mainframe configuration.")


class _CipCardOffloadConfigAPIRouterAppl_Type(DisplayString):
    """Custom type cipCardOffloadConfigAPIRouterAppl based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 10),
    )


_CipCardOffloadConfigAPIRouterAppl_Type.__name__ = "DisplayString"
_CipCardOffloadConfigAPIRouterAppl_Object = MibTableColumn
cipCardOffloadConfigAPIRouterAppl = _CipCardOffloadConfigAPIRouterAppl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 31, 1, 1, 1, 1, 9),
    _CipCardOffloadConfigAPIRouterAppl_Type()
)
cipCardOffloadConfigAPIRouterAppl.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipCardOffloadConfigAPIRouterAppl.setStatus("current")
if mibBuilder.loadTexts:
    cipCardOffloadConfigAPIRouterAppl.setDescription("Name of the router application providing the API services, as specified in the mainframe configuration.")
_CipCardOffloadConfigBroadcastEnable_Type = TruthValue
_CipCardOffloadConfigBroadcastEnable_Object = MibTableColumn
cipCardOffloadConfigBroadcastEnable = _CipCardOffloadConfigBroadcastEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 31, 1, 1, 1, 1, 10),
    _CipCardOffloadConfigBroadcastEnable_Type()
)
cipCardOffloadConfigBroadcastEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipCardOffloadConfigBroadcastEnable.setStatus("current")
if mibBuilder.loadTexts:
    cipCardOffloadConfigBroadcastEnable.setDescription("Control processing of broadcast frames for the path/device this instance of OFFLOAD is configured on. Enable turns broadcast processing on.")
_CipCardOffloadConfigRowStatus_Type = RowStatus
_CipCardOffloadConfigRowStatus_Object = MibTableColumn
cipCardOffloadConfigRowStatus = _CipCardOffloadConfigRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 31, 1, 1, 1, 1, 11),
    _CipCardOffloadConfigRowStatus_Type()
)
cipCardOffloadConfigRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipCardOffloadConfigRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cipCardOffloadConfigRowStatus.setDescription("This object is used by a management station to create or delete the row entry in cipCardOffloadConfigTable following the RowStatus textual convention.")
_CiscoTcpOffloadMibConformance_ObjectIdentity = ObjectIdentity
ciscoTcpOffloadMibConformance = _CiscoTcpOffloadMibConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 31, 2)
)
_CiscoTcpOffloadMibCompliances_ObjectIdentity = ObjectIdentity
ciscoTcpOffloadMibCompliances = _CiscoTcpOffloadMibCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 31, 2, 1)
)
_CiscoTcpOffloadMibGroups_ObjectIdentity = ObjectIdentity
ciscoTcpOffloadMibGroups = _CiscoTcpOffloadMibGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 31, 2, 2)
)

# Managed Objects groups

ciscoTcpOffloadGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 31, 2, 2, 1)
)
ciscoTcpOffloadGroup.setObjects(
      *(("CISCO-TCPOFFLOAD-MIB", "cipCardOffloadConfigPath"),
        ("CISCO-TCPOFFLOAD-MIB", "cipCardOffloadConfigDevice"),
        ("CISCO-TCPOFFLOAD-MIB", "cipCardOffloadConfigIpAddr"),
        ("CISCO-TCPOFFLOAD-MIB", "cipCardOffloadConfigHostName"),
        ("CISCO-TCPOFFLOAD-MIB", "cipCardOffloadConfigRouterName"),
        ("CISCO-TCPOFFLOAD-MIB", "cipCardOffloadConfigLinkHostAppl"),
        ("CISCO-TCPOFFLOAD-MIB", "cipCardOffloadConfigLinkRouterAppl"),
        ("CISCO-TCPOFFLOAD-MIB", "cipCardOffloadConfigAPIHostAppl"),
        ("CISCO-TCPOFFLOAD-MIB", "cipCardOffloadConfigAPIRouterAppl"),
        ("CISCO-TCPOFFLOAD-MIB", "cipCardOffloadConfigBroadcastEnable"),
        ("CISCO-TCPOFFLOAD-MIB", "cipCardOffloadConfigRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoTcpOffloadGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTcpOffloadGroup.setDescription("A collection of objects providing configuration capability.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoTcpOffloadMibCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 31, 2, 1, 1)
)
ciscoTcpOffloadMibCompliance.setObjects(
    ("CISCO-TCPOFFLOAD-MIB", "ciscoTcpOffloadGroup")
)
if mibBuilder.loadTexts:
    ciscoTcpOffloadMibCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTcpOffloadMibCompliance.setDescription("The compliance statement for the TcpIP Offload feature.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-TCPOFFLOAD-MIB",
    **{"ciscoTcpOffloadMIB": ciscoTcpOffloadMIB,
       "tcpOffloadObjects": tcpOffloadObjects,
       "cipCardOffloadConfig": cipCardOffloadConfig,
       "cipCardOffloadConfigTable": cipCardOffloadConfigTable,
       "cipCardOffloadConfigEntry": cipCardOffloadConfigEntry,
       "cipCardOffloadConfigPath": cipCardOffloadConfigPath,
       "cipCardOffloadConfigDevice": cipCardOffloadConfigDevice,
       "cipCardOffloadConfigIpAddr": cipCardOffloadConfigIpAddr,
       "cipCardOffloadConfigHostName": cipCardOffloadConfigHostName,
       "cipCardOffloadConfigRouterName": cipCardOffloadConfigRouterName,
       "cipCardOffloadConfigLinkHostAppl": cipCardOffloadConfigLinkHostAppl,
       "cipCardOffloadConfigLinkRouterAppl": cipCardOffloadConfigLinkRouterAppl,
       "cipCardOffloadConfigAPIHostAppl": cipCardOffloadConfigAPIHostAppl,
       "cipCardOffloadConfigAPIRouterAppl": cipCardOffloadConfigAPIRouterAppl,
       "cipCardOffloadConfigBroadcastEnable": cipCardOffloadConfigBroadcastEnable,
       "cipCardOffloadConfigRowStatus": cipCardOffloadConfigRowStatus,
       "ciscoTcpOffloadMibConformance": ciscoTcpOffloadMibConformance,
       "ciscoTcpOffloadMibCompliances": ciscoTcpOffloadMibCompliances,
       "ciscoTcpOffloadMibCompliance": ciscoTcpOffloadMibCompliance,
       "ciscoTcpOffloadMibGroups": ciscoTcpOffloadMibGroups,
       "ciscoTcpOffloadGroup": ciscoTcpOffloadGroup}
)
