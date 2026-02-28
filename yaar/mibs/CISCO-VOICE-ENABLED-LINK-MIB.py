# SNMP MIB module (CISCO-VOICE-ENABLED-LINK-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VOICE-ENABLED-LINK-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:16:13 2026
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

ciscoVoiceEnabledLinkMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 53)
)
if mibBuilder.loadTexts:
    ciscoVoiceEnabledLinkMIB.setLastUpdated("9905070000Z")
if mibBuilder.loadTexts:
    ciscoVoiceEnabledLinkMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVoiceEnabledLinkMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-voice@cisco.com")
if mibBuilder.loadTexts:
    ciscoVoiceEnabledLinkMIB.setDescription("This MIB module provides information about Voice Enabled ATM and Frame Relay Links used by the Cisco Switched voice protocol. The Cisco Switched voice protocol passes the default MAC address for its node to the next node in the path, in both call setup messages and keepalive requests and responses. This MAC address is stored at the remote node to identify where the incoming pvc originates. This information is then used by the Cisco Voice Manager Application to determine the voice network topology.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CvenabledlinkMIBObjects_ObjectIdentity = ObjectIdentity
cvenabledlinkMIBObjects = _CvenabledlinkMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 53, 1)
)
_CvEnabledLink_ObjectIdentity = ObjectIdentity
cvEnabledLink = _CvEnabledLink_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 53, 1, 1)
)
_CvEnabledDefaultMacAddr_Type = MacAddress
_CvEnabledDefaultMacAddr_Object = MibScalar
cvEnabledDefaultMacAddr = _CvEnabledDefaultMacAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 53, 1, 1, 1),
    _CvEnabledDefaultMacAddr_Type()
)
cvEnabledDefaultMacAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvEnabledDefaultMacAddr.setStatus("current")
if mibBuilder.loadTexts:
    cvEnabledDefaultMacAddr.setDescription("This item defines the Default MAC Address used by this node in call set up messages, keepalive requests and responses.")
_CvEnabledLinkTable_Object = MibTable
cvEnabledLinkTable = _CvEnabledLinkTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 53, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cvEnabledLinkTable.setStatus("current")
if mibBuilder.loadTexts:
    cvEnabledLinkTable.setDescription("This table contains information about ATM and Frame Relay Links used by voice over ATM and voice over Frame Relay calls.")
_CvEnabledLinkEntry_Object = MibTableRow
cvEnabledLinkEntry = _CvEnabledLinkEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 53, 1, 1, 2, 1)
)
cvEnabledLinkEntry.setIndexNames(
    (0, "CISCO-VOICE-ENABLED-LINK-MIB", "cvEnabledLinkIndex"),
)
if mibBuilder.loadTexts:
    cvEnabledLinkEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvEnabledLinkEntry.setDescription("The information regarding a single ATM or Frame Relay Link. An entry of this table is created when its associated pvc is enabled for carrying Cisco Switched voice traffic. The entry is deleted when its associated pvc is no longer enabled for Cisco Switched voice traffic.")


class _CvEnabledLinkIndex_Type(Integer32):
    """Custom type cvEnabledLinkIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483648),
    )


_CvEnabledLinkIndex_Type.__name__ = "Integer32"
_CvEnabledLinkIndex_Object = MibTableColumn
cvEnabledLinkIndex = _CvEnabledLinkIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 53, 1, 1, 2, 1, 1),
    _CvEnabledLinkIndex_Type()
)
cvEnabledLinkIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvEnabledLinkIndex.setStatus("current")
if mibBuilder.loadTexts:
    cvEnabledLinkIndex.setDescription("A monotonically increasing number, starting from zero, that is assigned to each link that is currently configured to carry Cisco Switched voice traffic. If a link is later unconfigured for voice traffic, the number assigned to it will not be reused. When the maximum value is reached, the value will wrap to zero and use a currently unassigned value.")


class _CvEnabledLinkType_Type(Integer32):
    """Custom type cvEnabledLinkType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("atm", 1),
          ("framerelay", 2))
    )


_CvEnabledLinkType_Type.__name__ = "Integer32"
_CvEnabledLinkType_Object = MibTableColumn
cvEnabledLinkType = _CvEnabledLinkType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 53, 1, 1, 2, 1, 2),
    _CvEnabledLinkType_Type()
)
cvEnabledLinkType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvEnabledLinkType.setStatus("current")
if mibBuilder.loadTexts:
    cvEnabledLinkType.setDescription("The object defines the type of link, either ATM or Frame Relay.")
_CvEnabledLinkInterfaceName_Type = DisplayString
_CvEnabledLinkInterfaceName_Object = MibTableColumn
cvEnabledLinkInterfaceName = _CvEnabledLinkInterfaceName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 53, 1, 1, 2, 1, 3),
    _CvEnabledLinkInterfaceName_Type()
)
cvEnabledLinkInterfaceName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvEnabledLinkInterfaceName.setStatus("current")
if mibBuilder.loadTexts:
    cvEnabledLinkInterfaceName.setDescription("The object specifies the iFName of the peer interface that is used for the voice over ATM/FR call. A zero length string indicates that the value is unavailable.")


class _CvEnabledLinkVpiDlci_Type(Integer32):
    """Custom type cvEnabledLinkVpiDlci based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_CvEnabledLinkVpiDlci_Type.__name__ = "Integer32"
_CvEnabledLinkVpiDlci_Object = MibTableColumn
cvEnabledLinkVpiDlci = _CvEnabledLinkVpiDlci_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 53, 1, 1, 2, 1, 4),
    _CvEnabledLinkVpiDlci_Type()
)
cvEnabledLinkVpiDlci.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvEnabledLinkVpiDlci.setStatus("current")
if mibBuilder.loadTexts:
    cvEnabledLinkVpiDlci.setDescription("The VPI or DLCI used for this ATM/Frame Relay connection.")


class _CvEnabledLinkVci_Type(Integer32):
    """Custom type cvEnabledLinkVci based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CvEnabledLinkVci_Type.__name__ = "Integer32"
_CvEnabledLinkVci_Object = MibTableColumn
cvEnabledLinkVci = _CvEnabledLinkVci_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 53, 1, 1, 2, 1, 5),
    _CvEnabledLinkVci_Type()
)
cvEnabledLinkVci.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvEnabledLinkVci.setStatus("current")
if mibBuilder.loadTexts:
    cvEnabledLinkVci.setDescription("The VCI used, if it is an ATM connection.")
_CvEnabledLinkRemoteMacAddr_Type = MacAddress
_CvEnabledLinkRemoteMacAddr_Object = MibTableColumn
cvEnabledLinkRemoteMacAddr = _CvEnabledLinkRemoteMacAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 53, 1, 1, 2, 1, 6),
    _CvEnabledLinkRemoteMacAddr_Type()
)
cvEnabledLinkRemoteMacAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvEnabledLinkRemoteMacAddr.setStatus("current")
if mibBuilder.loadTexts:
    cvEnabledLinkRemoteMacAddr.setDescription("The default MAC address of the node at the other end of the link.")
_CiscoVoiceEnabledLinkMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
ciscoVoiceEnabledLinkMIBNotificationPrefix = _CiscoVoiceEnabledLinkMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 53, 2)
)
_CiscoVoiceEnabledLinkMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoVoiceEnabledLinkMIBNotifications = _CiscoVoiceEnabledLinkMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 53, 2, 0)
)
_CiscoVoiceEnabledlinkMIBConformance_ObjectIdentity = ObjectIdentity
ciscoVoiceEnabledlinkMIBConformance = _CiscoVoiceEnabledlinkMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 53, 3)
)
_CiscoVoiceEnabledlinkMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoVoiceEnabledlinkMIBCompliances = _CiscoVoiceEnabledlinkMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 53, 3, 1)
)
_CiscoVoiceEnabledlinkMIBGroups_ObjectIdentity = ObjectIdentity
ciscoVoiceEnabledlinkMIBGroups = _CiscoVoiceEnabledlinkMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 53, 3, 2)
)

# Managed Objects groups

cvEnabledMacAddrGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 53, 3, 2, 1)
)
cvEnabledMacAddrGroup.setObjects(
    ("CISCO-VOICE-ENABLED-LINK-MIB", "cvEnabledDefaultMacAddr")
)
if mibBuilder.loadTexts:
    cvEnabledMacAddrGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvEnabledMacAddrGroup.setDescription("A collection of objects providing the Default Mac Address capability.")

cvEnabledLinkGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 53, 3, 2, 2)
)
cvEnabledLinkGroup.setObjects(
      *(("CISCO-VOICE-ENABLED-LINK-MIB", "cvEnabledLinkIndex"),
        ("CISCO-VOICE-ENABLED-LINK-MIB", "cvEnabledLinkType"),
        ("CISCO-VOICE-ENABLED-LINK-MIB", "cvEnabledLinkInterfaceName"),
        ("CISCO-VOICE-ENABLED-LINK-MIB", "cvEnabledLinkVpiDlci"),
        ("CISCO-VOICE-ENABLED-LINK-MIB", "cvEnabledLinkVci"),
        ("CISCO-VOICE-ENABLED-LINK-MIB", "cvEnabledLinkRemoteMacAddr"))
)
if mibBuilder.loadTexts:
    cvEnabledLinkGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvEnabledLinkGroup.setDescription("A collection of objects providing the Voice Enabled Link entry capability.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoVoiceEnabledlinkMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 53, 3, 1, 1)
)
ciscoVoiceEnabledlinkMIBCompliance.setObjects(
      *(("CISCO-VOICE-ENABLED-LINK-MIB", "cvEnabledMacAddrGroup"),
        ("CISCO-VOICE-ENABLED-LINK-MIB", "cvEnabledLinkGroup"))
)
if mibBuilder.loadTexts:
    ciscoVoiceEnabledlinkMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoVoiceEnabledlinkMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO VOICE ENABLED LINK MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VOICE-ENABLED-LINK-MIB",
    **{"ciscoVoiceEnabledLinkMIB": ciscoVoiceEnabledLinkMIB,
       "cvenabledlinkMIBObjects": cvenabledlinkMIBObjects,
       "cvEnabledLink": cvEnabledLink,
       "cvEnabledDefaultMacAddr": cvEnabledDefaultMacAddr,
       "cvEnabledLinkTable": cvEnabledLinkTable,
       "cvEnabledLinkEntry": cvEnabledLinkEntry,
       "cvEnabledLinkIndex": cvEnabledLinkIndex,
       "cvEnabledLinkType": cvEnabledLinkType,
       "cvEnabledLinkInterfaceName": cvEnabledLinkInterfaceName,
       "cvEnabledLinkVpiDlci": cvEnabledLinkVpiDlci,
       "cvEnabledLinkVci": cvEnabledLinkVci,
       "cvEnabledLinkRemoteMacAddr": cvEnabledLinkRemoteMacAddr,
       "ciscoVoiceEnabledLinkMIBNotificationPrefix": ciscoVoiceEnabledLinkMIBNotificationPrefix,
       "ciscoVoiceEnabledLinkMIBNotifications": ciscoVoiceEnabledLinkMIBNotifications,
       "ciscoVoiceEnabledlinkMIBConformance": ciscoVoiceEnabledlinkMIBConformance,
       "ciscoVoiceEnabledlinkMIBCompliances": ciscoVoiceEnabledlinkMIBCompliances,
       "ciscoVoiceEnabledlinkMIBCompliance": ciscoVoiceEnabledlinkMIBCompliance,
       "ciscoVoiceEnabledlinkMIBGroups": ciscoVoiceEnabledlinkMIBGroups,
       "cvEnabledMacAddrGroup": cvEnabledMacAddrGroup,
       "cvEnabledLinkGroup": cvEnabledLinkGroup}
)
