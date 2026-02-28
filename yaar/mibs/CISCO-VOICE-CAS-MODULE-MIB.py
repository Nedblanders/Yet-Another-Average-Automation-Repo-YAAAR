# SNMP MIB module (CISCO-VOICE-CAS-MODULE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VOICE-CAS-MODULE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:15:43 2026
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

(EntPhysicalIndexOrZero,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "EntPhysicalIndexOrZero")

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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention")


# MODULE-IDENTITY

ciscoVoiceCasModuleMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 389)
)
if mibBuilder.loadTexts:
    ciscoVoiceCasModuleMIB.setRevisions(
        ("2004-03-15 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoVoiceCasModuleMIB.setLastUpdated("200403150000Z")
if mibBuilder.loadTexts:
    ciscoVoiceCasModuleMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVoiceCasModuleMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-voice-gateway@cisco.com")
if mibBuilder.loadTexts:
    ciscoVoiceCasModuleMIB.setDescription("This MIB is used to support Programmable CAS signaling Bit configuration on modules that support voice traffic. This MIB will enable programming of the CAS bits in order to translate incoming/outgoing bit patterns from/to the TDM or packet side interface. Terminology: ABCD - Signaling bits describing off-hook, on-hook, idle, flash, etc events. DSP - Digital Signal Processing CAS - Channal Associated Signaling E&M - Ear and Mouth Protocol TDM - Time Division Multiplexed ")


# Types definitions


# TEXTUAL-CONVENTIONS



class CvcmCasPatternBitPosition(TextualConvention, Bits):
    status = "current"
    namedValues = NamedValues(
        *(("dBit", 0),
          ("cBit", 1),
          ("bBit", 2),
          ("aBit", 3))
    )
    if mibBuilder.loadTexts:
        description = "Defines the bit positions for the incoming and outgoing ABCD bit patterns. All positions need to be set to 0 or 1 in order to have the correct pattern. dBit : Position of the D bit in the ABCD bit pattern cBit : Position of the C bit in the ABCD bit pattern bBit : Position of the B bit in the ABCD bit pattern aBit : Position of the A bit in the ABCD bit pattern "


class CvcmCasBitAction(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12)
        )
    )
    namedValues = NamedValues(
        *(("casBitNoAction", 1),
          ("casBitSetToZero", 2),
          ("casBitSetToOne", 3),
          ("casBitInvertBit", 4),
          ("casBitInvertABit", 5),
          ("casBitInvertBBit", 6),
          ("casBitInvertCBit", 7),
          ("casBitInvertDBit", 8),
          ("casBitABit", 9),
          ("casBitBBit", 10),
          ("casBitCBit", 11),
          ("casBitDBit", 12))
    )

    if mibBuilder.loadTexts:
        description = "Defines the actions that can be performed on the CAS ABCD bits. casBitNoAction : No action on the bit specifed. Maintain incoming bit value. casBitSetToZero : Set bit to zero casBitSetToOne : Set bit to one casBitInvertBit : Invert incoming bit casBitInvertABit : Invert A bit and apply to the bit location specified casBitInvertBBit : Invert B bit and apply to the bit location specified casBitInvertCBit : Invert C bit and apply to the bit location specified casBitInvertDBit : Invert D bit and apply to the bit location specified casBitABit : Apply A bit value to the bit location specified casBitBBit : Apply B bit value to the bit location specified casBitCBit : Apply C bit value to the bit location specified casBitDBit : Apply D bit value to the bit location specified "


# MIB Managed Objects in the order of their OIDs

_CiscoVoiceCasModuleNotifs_ObjectIdentity = ObjectIdentity
ciscoVoiceCasModuleNotifs = _CiscoVoiceCasModuleNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 389, 0)
)
_CiscoVoiceCasModuleObjects_ObjectIdentity = ObjectIdentity
ciscoVoiceCasModuleObjects = _CiscoVoiceCasModuleObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 389, 1)
)
_CvcmCasConfig_ObjectIdentity = ObjectIdentity
cvcmCasConfig = _CvcmCasConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 389, 1, 1)
)
_CvcmABCDBitTemplateConfigTable_Object = MibTable
cvcmABCDBitTemplateConfigTable = _CvcmABCDBitTemplateConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 389, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cvcmABCDBitTemplateConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cvcmABCDBitTemplateConfigTable.setDescription("This table is used to configure templates on the module/card. These templates provide mapping information between the incoming CAS ABCD signaling bit patterns and the outgoing ABCD signaling bit patterns. The outgoing bit patterns are derived from the incoming bit patterns by applying a set of actions to each incoming bit. Thus, this table essentially contains configuration information about CAS ABCD signaling bits. The ABCD bit carries signaling information describing off-hook, on-hook event etc on a T1 or E1. The pattern representations differ in CAS variants on a T1 and E1. For example: On T1: E&M protocol ABCD seized is 1100 On E1: CAS-R2 signaling ABCD seized is 0001 This table is configured on a per module/ card basis. Further, one can have multiple different actions performed on the different bits (A, B, C or D) consecutively for the same incoming ABCD bit index. However, a given bit position can only have one action being performed on it for a given incoming bit pattern. For example, for a given incoming bit index, one can define the 'A' bit to be set to 0, the 'B' bit to be swapped with the 'C' bit, the 'C' bit to be swapped with the 'B' bit and the 'D' bit to be inverted. Thus, using this table, the user can create a template with name (cvcmCasTemplateName) 'Template1' where for incoming pattern (cvcmABCDIncomingPattern) '0000', the action on the A bit (cvcmCasABitAction) is 'casBitSetToZero', the action on the B bit (cvcmCasBBitAction) is 'casBitCBit', the action on the C bit (cvcmCasCBitAction) is 'casBitBBit' and the action on the D bit (cvcmCasDBitAction) is 'casBitInvertBit'. This will create one entry in 'Template1' where the resultant outgoing pattern (cvcmABCDOutgoingPattern) will be '0001'. ")
_CvcmABCDBitTemplateConfigEntry_Object = MibTableRow
cvcmABCDBitTemplateConfigEntry = _CvcmABCDBitTemplateConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 389, 1, 1, 1, 1)
)
cvcmABCDBitTemplateConfigEntry.setIndexNames(
    (0, "CISCO-VOICE-CAS-MODULE-MIB", "cvcmModuleIndex"),
    (0, "CISCO-VOICE-CAS-MODULE-MIB", "cvcmCasTemplateIndex"),
    (0, "CISCO-VOICE-CAS-MODULE-MIB", "cvcmABCDPatternIndex"),
)
if mibBuilder.loadTexts:
    cvcmABCDBitTemplateConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvcmABCDBitTemplateConfigEntry.setDescription("An entry in the table. Each entry consists of user defined CAS ABCD bit information to configure a transmit or received signaling channel on a DSP. ")


class _CvcmModuleIndex_Type(Unsigned32):
    """Custom type cvcmModuleIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CvcmModuleIndex_Type.__name__ = "Unsigned32"
_CvcmModuleIndex_Object = MibTableColumn
cvcmModuleIndex = _CvcmModuleIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 389, 1, 1, 1, 1, 1),
    _CvcmModuleIndex_Type()
)
cvcmModuleIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvcmModuleIndex.setStatus("current")
if mibBuilder.loadTexts:
    cvcmModuleIndex.setDescription(" This object uniquely identifies the card/ module where this table resides. It could be the slot number of the module or be 1 where 'module' is not applicable. ")


class _CvcmCasTemplateIndex_Type(Unsigned32):
    """Custom type cvcmCasTemplateIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CvcmCasTemplateIndex_Type.__name__ = "Unsigned32"
_CvcmCasTemplateIndex_Object = MibTableColumn
cvcmCasTemplateIndex = _CvcmCasTemplateIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 389, 1, 1, 1, 1, 2),
    _CvcmCasTemplateIndex_Type()
)
cvcmCasTemplateIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvcmCasTemplateIndex.setStatus("current")
if mibBuilder.loadTexts:
    cvcmCasTemplateIndex.setDescription("This object will index into the template that is configured in this table. ")


class _CvcmABCDPatternIndex_Type(Unsigned32):
    """Custom type cvcmABCDPatternIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 16),
    )


_CvcmABCDPatternIndex_Type.__name__ = "Unsigned32"
_CvcmABCDPatternIndex_Object = MibTableColumn
cvcmABCDPatternIndex = _CvcmABCDPatternIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 389, 1, 1, 1, 1, 3),
    _CvcmABCDPatternIndex_Type()
)
cvcmABCDPatternIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvcmABCDPatternIndex.setStatus("current")
if mibBuilder.loadTexts:
    cvcmABCDPatternIndex.setDescription("Will be used to index into a particular pattern mapping in the template that is configured. Since there are only 4 signaling bits (A, B, C, D), there can only be (2^4) or 16 patterns per template. ")
_CvcmModulePhysicalIndex_Type = EntPhysicalIndexOrZero
_CvcmModulePhysicalIndex_Object = MibTableColumn
cvcmModulePhysicalIndex = _CvcmModulePhysicalIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 389, 1, 1, 1, 1, 4),
    _CvcmModulePhysicalIndex_Type()
)
cvcmModulePhysicalIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvcmModulePhysicalIndex.setStatus("current")
if mibBuilder.loadTexts:
    cvcmModulePhysicalIndex.setDescription("This object represents the entPhysicalIndex of the module where this table is being configured. If the entPhysicalTable is not supported on the SNMP agent, then the value of this object will be zero. ")
_CvcmCasTemplateName_Type = SnmpAdminString
_CvcmCasTemplateName_Object = MibTableColumn
cvcmCasTemplateName = _CvcmCasTemplateName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 389, 1, 1, 1, 1, 5),
    _CvcmCasTemplateName_Type()
)
cvcmCasTemplateName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvcmCasTemplateName.setStatus("current")
if mibBuilder.loadTexts:
    cvcmCasTemplateName.setDescription("This object identifies the name of the template configured. This object needs to be unique among all the instances of the cvcmABCDBitTemplateConfigTable. The SNMP agent will need to validate this value for uniqueness. ")
_CvcmABCDIncomingPattern_Type = CvcmCasPatternBitPosition
_CvcmABCDIncomingPattern_Object = MibTableColumn
cvcmABCDIncomingPattern = _CvcmABCDIncomingPattern_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 389, 1, 1, 1, 1, 6),
    _CvcmABCDIncomingPattern_Type()
)
cvcmABCDIncomingPattern.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvcmABCDIncomingPattern.setStatus("current")
if mibBuilder.loadTexts:
    cvcmABCDIncomingPattern.setDescription("This object identifies the ABCD signaling bits that are received by the module. The actions specified in 'cvcmCasABitAction', 'cvcmCasBBitAction', 'cvcmCasCBitAction' and 'cvcmCasDBitAction' are applied to this object. ")
_CvcmABCDOutgoingPattern_Type = CvcmCasPatternBitPosition
_CvcmABCDOutgoingPattern_Object = MibTableColumn
cvcmABCDOutgoingPattern = _CvcmABCDOutgoingPattern_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 389, 1, 1, 1, 1, 7),
    _CvcmABCDOutgoingPattern_Type()
)
cvcmABCDOutgoingPattern.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvcmABCDOutgoingPattern.setStatus("current")
if mibBuilder.loadTexts:
    cvcmABCDOutgoingPattern.setDescription("This object identifies the ABCD signaling bits defined by user, and downloaded to DSP signaling channel. This pattern is derived from the actions specified in 'cvcmCasABitAction', 'cvcmCasBBitAction', 'cvcmCasCBitAction' and 'cvcmCasDBitAction'. The same pattern can map to different cvcmABCDIncomingPattern depending on the set of actions. This pattern is mapped to input ABCD bit pattern received and reported to the TDM or network side. ")


class _CvcmCasABitAction_Type(CvcmCasBitAction):
    """Custom type cvcmCasABitAction based on CvcmCasBitAction"""
    defaultValue = 9


_CvcmCasABitAction_Type.__name__ = "CvcmCasBitAction"
_CvcmCasABitAction_Object = MibTableColumn
cvcmCasABitAction = _CvcmCasABitAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 389, 1, 1, 1, 1, 8),
    _CvcmCasABitAction_Type()
)
cvcmCasABitAction.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvcmCasABitAction.setStatus("current")
if mibBuilder.loadTexts:
    cvcmCasABitAction.setDescription("This object identifies the action on the 'A' bit of the incoming ABCD bit pattern specified in cvcmABCDIncomingPattern. For this object, 'cvcmInvertBit' is same as 'cvcmInvertABit', 'cvcmNoAction' is same as 'cvcmABit'. ")


class _CvcmCasBBitAction_Type(CvcmCasBitAction):
    """Custom type cvcmCasBBitAction based on CvcmCasBitAction"""
    defaultValue = 10


_CvcmCasBBitAction_Type.__name__ = "CvcmCasBitAction"
_CvcmCasBBitAction_Object = MibTableColumn
cvcmCasBBitAction = _CvcmCasBBitAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 389, 1, 1, 1, 1, 9),
    _CvcmCasBBitAction_Type()
)
cvcmCasBBitAction.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvcmCasBBitAction.setStatus("current")
if mibBuilder.loadTexts:
    cvcmCasBBitAction.setDescription("This object identifies the action on the 'B' bit of the incoming ABCD bit pattern specified in cvcmABCDIncomingPattern. For this object, 'cvcmInvertBit' is same as 'cvcmInvertBBit', 'cvcmNoAction' is same as 'cvcmBBit'. ")


class _CvcmCasCBitAction_Type(CvcmCasBitAction):
    """Custom type cvcmCasCBitAction based on CvcmCasBitAction"""
    defaultValue = 11


_CvcmCasCBitAction_Type.__name__ = "CvcmCasBitAction"
_CvcmCasCBitAction_Object = MibTableColumn
cvcmCasCBitAction = _CvcmCasCBitAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 389, 1, 1, 1, 1, 10),
    _CvcmCasCBitAction_Type()
)
cvcmCasCBitAction.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvcmCasCBitAction.setStatus("current")
if mibBuilder.loadTexts:
    cvcmCasCBitAction.setDescription("This object identifies the action on the 'C' bit of the incoming ABCD bit pattern specified in cvcmABCDIncomingPattern. For this object, 'cvcmInvertBit' is same as 'cvcmInvertCBit', 'cvcmNoAction' is same as 'cvcmCBit'. ")


class _CvcmCasDBitAction_Type(CvcmCasBitAction):
    """Custom type cvcmCasDBitAction based on CvcmCasBitAction"""
    defaultValue = 12


_CvcmCasDBitAction_Type.__name__ = "CvcmCasBitAction"
_CvcmCasDBitAction_Object = MibTableColumn
cvcmCasDBitAction = _CvcmCasDBitAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 389, 1, 1, 1, 1, 11),
    _CvcmCasDBitAction_Type()
)
cvcmCasDBitAction.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvcmCasDBitAction.setStatus("current")
if mibBuilder.loadTexts:
    cvcmCasDBitAction.setDescription("This object identifies the action on the 'D' bit of the incoming ABCD bit pattern specified in cvcmABCDIncomingPattern. For this object, 'cvcmInvertBit' is same as 'cvcmInvertDBit', 'cvcmNoAction' is same as 'cvcmDBit'. ")
_CvcmCasBitRowStatus_Type = RowStatus
_CvcmCasBitRowStatus_Object = MibTableColumn
cvcmCasBitRowStatus = _CvcmCasBitRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 389, 1, 1, 1, 1, 12),
    _CvcmCasBitRowStatus_Type()
)
cvcmCasBitRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvcmCasBitRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cvcmCasBitRowStatus.setDescription("An entry may be created using the 'createAndGo' option. When the row is successfully created, the object will be set to 'active' by the agent. An entry may be deleted by setting the object to 'destroy'. ")
_CvcmMIBConformance_ObjectIdentity = ObjectIdentity
cvcmMIBConformance = _CvcmMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 389, 2)
)
_CvcmMIBGroups_ObjectIdentity = ObjectIdentity
cvcmMIBGroups = _CvcmMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 389, 2, 1)
)
_CvcmMIBCompliances_ObjectIdentity = ObjectIdentity
cvcmMIBCompliances = _CvcmMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 389, 2, 2)
)

# Managed Objects groups

cvcmCasBitGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 389, 2, 1, 1)
)
cvcmCasBitGroup.setObjects(
      *(("CISCO-VOICE-CAS-MODULE-MIB", "cvcmModulePhysicalIndex"),
        ("CISCO-VOICE-CAS-MODULE-MIB", "cvcmCasTemplateName"),
        ("CISCO-VOICE-CAS-MODULE-MIB", "cvcmABCDIncomingPattern"),
        ("CISCO-VOICE-CAS-MODULE-MIB", "cvcmABCDOutgoingPattern"),
        ("CISCO-VOICE-CAS-MODULE-MIB", "cvcmCasABitAction"),
        ("CISCO-VOICE-CAS-MODULE-MIB", "cvcmCasBBitAction"),
        ("CISCO-VOICE-CAS-MODULE-MIB", "cvcmCasCBitAction"),
        ("CISCO-VOICE-CAS-MODULE-MIB", "cvcmCasDBitAction"),
        ("CISCO-VOICE-CAS-MODULE-MIB", "cvcmCasBitRowStatus"))
)
if mibBuilder.loadTexts:
    cvcmCasBitGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvcmCasBitGroup.setDescription("A collection of objects used for configuring DSP signaling channel. ")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoVoiceCasModuleMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 389, 2, 2, 1)
)
ciscoVoiceCasModuleMIBCompliance.setObjects(
    ("CISCO-VOICE-CAS-MODULE-MIB", "cvcmCasBitGroup")
)
if mibBuilder.loadTexts:
    ciscoVoiceCasModuleMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoVoiceCasModuleMIBCompliance.setDescription("Compliance statement for CISCO-VOICE-CAS-MODULE-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VOICE-CAS-MODULE-MIB",
    **{"CvcmCasPatternBitPosition": CvcmCasPatternBitPosition,
       "CvcmCasBitAction": CvcmCasBitAction,
       "ciscoVoiceCasModuleMIB": ciscoVoiceCasModuleMIB,
       "ciscoVoiceCasModuleNotifs": ciscoVoiceCasModuleNotifs,
       "ciscoVoiceCasModuleObjects": ciscoVoiceCasModuleObjects,
       "cvcmCasConfig": cvcmCasConfig,
       "cvcmABCDBitTemplateConfigTable": cvcmABCDBitTemplateConfigTable,
       "cvcmABCDBitTemplateConfigEntry": cvcmABCDBitTemplateConfigEntry,
       "cvcmModuleIndex": cvcmModuleIndex,
       "cvcmCasTemplateIndex": cvcmCasTemplateIndex,
       "cvcmABCDPatternIndex": cvcmABCDPatternIndex,
       "cvcmModulePhysicalIndex": cvcmModulePhysicalIndex,
       "cvcmCasTemplateName": cvcmCasTemplateName,
       "cvcmABCDIncomingPattern": cvcmABCDIncomingPattern,
       "cvcmABCDOutgoingPattern": cvcmABCDOutgoingPattern,
       "cvcmCasABitAction": cvcmCasABitAction,
       "cvcmCasBBitAction": cvcmCasBBitAction,
       "cvcmCasCBitAction": cvcmCasCBitAction,
       "cvcmCasDBitAction": cvcmCasDBitAction,
       "cvcmCasBitRowStatus": cvcmCasBitRowStatus,
       "cvcmMIBConformance": cvcmMIBConformance,
       "cvcmMIBGroups": cvcmMIBGroups,
       "cvcmCasBitGroup": cvcmCasBitGroup,
       "cvcmMIBCompliances": cvcmMIBCompliances,
       "ciscoVoiceCasModuleMIBCompliance": ciscoVoiceCasModuleMIBCompliance}
)
