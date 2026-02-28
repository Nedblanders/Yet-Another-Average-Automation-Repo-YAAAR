# SNMP MIB module (CISCO-VOICE-CARD-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VOICE-CARD-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:15:37 2026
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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoVoiceCard = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 300576)
)
if mibBuilder.loadTexts:
    ciscoVoiceCard.setRevisions(
        ("2002-02-15 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoVoiceCard.setLastUpdated("200202150000Z")
if mibBuilder.loadTexts:
    ciscoVoiceCard.setOrganization("Cisco Systems, Inc")
if mibBuilder.loadTexts:
    ciscoVoiceCard.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-voice@cisco.com")
if mibBuilder.loadTexts:
    ciscoVoiceCard.setDescription("The MIB module to configure voice-card specific parameters such as codec complexity in voice- enabled cisco routers.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoVoiceCardNotifications_ObjectIdentity = ObjectIdentity
ciscoVoiceCardNotifications = _CiscoVoiceCardNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 300576, 0)
)
_CiscoVoiceCardObjects_ObjectIdentity = ObjectIdentity
ciscoVoiceCardObjects = _CiscoVoiceCardObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 300576, 1)
)
_CVoiceCardTable_Object = MibTable
cVoiceCardTable = _CVoiceCardTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300576, 1, 1)
)
if mibBuilder.loadTexts:
    cVoiceCardTable.setStatus("current")
if mibBuilder.loadTexts:
    cVoiceCardTable.setDescription("A list of voice card entries. The number of entries is the number of slots in the router.")
_CVoiceCardEntry_Object = MibTableRow
cVoiceCardEntry = _CVoiceCardEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300576, 1, 1, 1)
)
cVoiceCardEntry.setIndexNames(
    (0, "CISCO-VOICE-CARD-MIB", "cVoiceCardIndex"),
)
if mibBuilder.loadTexts:
    cVoiceCardEntry.setStatus("current")
if mibBuilder.loadTexts:
    cVoiceCardEntry.setDescription("An entry containing management information applicable to a particular voice card. The number of entries is the same as the number of slots in the router. This is a constant for a given router.")


class _CVoiceCardIndex_Type(Unsigned32):
    """Custom type cVoiceCardIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_CVoiceCardIndex_Type.__name__ = "Unsigned32"
_CVoiceCardIndex_Object = MibTableColumn
cVoiceCardIndex = _CVoiceCardIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300576, 1, 1, 1, 1),
    _CVoiceCardIndex_Type()
)
cVoiceCardIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cVoiceCardIndex.setStatus("current")
if mibBuilder.loadTexts:
    cVoiceCardIndex.setDescription("A unique value, greater than zero, used to index the cVoiceCardTable.")


class _CVoiceCardSlotNumber_Type(Unsigned32):
    """Custom type cVoiceCardSlotNumber based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CVoiceCardSlotNumber_Type.__name__ = "Unsigned32"
_CVoiceCardSlotNumber_Object = MibTableColumn
cVoiceCardSlotNumber = _CVoiceCardSlotNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300576, 1, 1, 1, 2),
    _CVoiceCardSlotNumber_Type()
)
cVoiceCardSlotNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cVoiceCardSlotNumber.setStatus("current")
if mibBuilder.loadTexts:
    cVoiceCardSlotNumber.setDescription("The slot number of the slot containing this voice card.")


class _CVoiceCardCodecComplexity_Type(Integer32):
    """Custom type cVoiceCardCodecComplexity based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(2,
              4)
        )
    )
    namedValues = NamedValues(
        *(("hc", 2),
          ("mc", 4))
    )


_CVoiceCardCodecComplexity_Type.__name__ = "Integer32"
_CVoiceCardCodecComplexity_Object = MibTableColumn
cVoiceCardCodecComplexity = _CVoiceCardCodecComplexity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300576, 1, 1, 1, 3),
    _CVoiceCardCodecComplexity_Type()
)
cVoiceCardCodecComplexity.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cVoiceCardCodecComplexity.setStatus("current")
if mibBuilder.loadTexts:
    cVoiceCardCodecComplexity.setDescription("Determines whether the voice ports in the card can support all codecs or not. Medium complexity configuration can not support all codecs, while High Complexity configuration supports all codecs. The card may support all types of codecs listed, but the NMS setting a value will force the card only to use the codecs limited by the Codec Complexity configured.")


class _CVoiceCardAdminStatus_Type(Integer32):
    """Custom type cVoiceCardAdminStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2))
    )


_CVoiceCardAdminStatus_Type.__name__ = "Integer32"
_CVoiceCardAdminStatus_Object = MibTableColumn
cVoiceCardAdminStatus = _CVoiceCardAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300576, 1, 1, 1, 4),
    _CVoiceCardAdminStatus_Type()
)
cVoiceCardAdminStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cVoiceCardAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    cVoiceCardAdminStatus.setDescription("Administrative status of the voice card. The voice card is administratively down if all voice ports are shut. The agent changes the status whenever the status of the voice card changes in the router. The voice card changes state immediately when the NMS changes the state of this object.")
_CiscoVoiceCardConformance_ObjectIdentity = ObjectIdentity
ciscoVoiceCardConformance = _CiscoVoiceCardConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 300576, 2)
)
_CiscoVoiceCardMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoVoiceCardMIBCompliances = _CiscoVoiceCardMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 300576, 2, 1)
)
_CiscoVoiceCardMIBGroups_ObjectIdentity = ObjectIdentity
ciscoVoiceCardMIBGroups = _CiscoVoiceCardMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 300576, 2, 2)
)

# Managed Objects groups

ciscoVoiceCardGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300576, 2, 2, 1)
)
ciscoVoiceCardGroup.setObjects(
      *(("CISCO-VOICE-CARD-MIB", "cVoiceCardSlotNumber"),
        ("CISCO-VOICE-CARD-MIB", "cVoiceCardCodecComplexity"),
        ("CISCO-VOICE-CARD-MIB", "cVoiceCardAdminStatus"))
)
if mibBuilder.loadTexts:
    ciscoVoiceCardGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVoiceCardGroup.setDescription("A collection of objects providing voice card specific functionality.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoVoiceCardMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 300576, 2, 1, 1)
)
ciscoVoiceCardMIBCompliance.setObjects(
    ("CISCO-VOICE-CARD-MIB", "ciscoVoiceCardGroup")
)
if mibBuilder.loadTexts:
    ciscoVoiceCardMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoVoiceCardMIBCompliance.setDescription("Describes the requirements for conformance to the Cisco Voice Card MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VOICE-CARD-MIB",
    **{"ciscoVoiceCard": ciscoVoiceCard,
       "ciscoVoiceCardNotifications": ciscoVoiceCardNotifications,
       "ciscoVoiceCardObjects": ciscoVoiceCardObjects,
       "cVoiceCardTable": cVoiceCardTable,
       "cVoiceCardEntry": cVoiceCardEntry,
       "cVoiceCardIndex": cVoiceCardIndex,
       "cVoiceCardSlotNumber": cVoiceCardSlotNumber,
       "cVoiceCardCodecComplexity": cVoiceCardCodecComplexity,
       "cVoiceCardAdminStatus": cVoiceCardAdminStatus,
       "ciscoVoiceCardConformance": ciscoVoiceCardConformance,
       "ciscoVoiceCardMIBCompliances": ciscoVoiceCardMIBCompliances,
       "ciscoVoiceCardMIBCompliance": ciscoVoiceCardMIBCompliance,
       "ciscoVoiceCardMIBGroups": ciscoVoiceCardMIBGroups,
       "ciscoVoiceCardGroup": ciscoVoiceCardGroup}
)
