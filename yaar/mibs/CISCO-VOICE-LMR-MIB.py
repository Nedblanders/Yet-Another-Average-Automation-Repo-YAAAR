# SNMP MIB module (CISCO-VOICE-LMR-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VOICE-LMR-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:16:40 2026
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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoVoiceLmrMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 510)
)
if mibBuilder.loadTexts:
    ciscoVoiceLmrMIB.setRevisions(
        ("2004-10-14 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoVoiceLmrMIB.setLastUpdated("200410140000Z")
if mibBuilder.loadTexts:
    ciscoVoiceLmrMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVoiceLmrMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-voice@cisco.com")
if mibBuilder.loadTexts:
    ciscoVoiceLmrMIB.setDescription("This MIB module provides management of voice tone signal as static injected tone for Land Mobile Radio The tone signal includes tone, pause, guard/idle tone. User can configure a sequence of tone and pause to be played out before any voice sample is played out. These tones are used to wake up the radio and select the radio channel. During the voice playout, a configured guard tone will be mixed with the voice to keep the radio active. For some radio systems, there is no need for the guard tone, but a configured idle tone is needed to inform the radio that the channel is idle. It is possible that the radio system will generate guard/idle tone. In that case, the IOS can instruct the DSP to filter out the radio generated guard/idle tone by enabling digital filter. Digital filter is able to filter out either 1950HZ or 2175HZ tone. ")


# Types definitions


# TEXTUAL-CONVENTIONS



class VoiceFrequency(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4000),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention is used to represent the audible voice frequency between 1HZ to 4000HZ. Value 0 indicates this textual convention is not configured. "


class VoiceAmplitude(TextualConvention, Integer32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-30, 3),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention is used to represent the amplitude of voice between -30 to 3 dbm. dbm is the absolute output and input optical power levels in mW. "


class LmrToneDuration(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 500),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention is used to represent the duration of tone played. It is measured in milliseconds. "


# MIB Managed Objects in the order of their OIDs

_CvlMIBObjects_ObjectIdentity = ObjectIdentity
cvlMIBObjects = _CvlMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1)
)
_CvlToneObjects_ObjectIdentity = ObjectIdentity
cvlToneObjects = _CvlToneObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 1)
)
_CvlClassTable_Object = MibTable
cvlClassTable = _CvlClassTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cvlClassTable.setStatus("current")
if mibBuilder.loadTexts:
    cvlClassTable.setDescription("The table contains the LMR guard/idle tone frequency and amplitude. It also specifies what frequency will be filtered out from radio voice input by dsp digital filter. ")
_CvlClassEntry_Object = MibTableRow
cvlClassEntry = _CvlClassEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 1, 1, 1)
)
cvlClassEntry.setIndexNames(
    (0, "CISCO-VOICE-LMR-MIB", "cvlClassIndex"),
)
if mibBuilder.loadTexts:
    cvlClassEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvlClassEntry.setDescription("A concept row in cvlClassTable. It has class name, tone frequency, tone amplitude, guard/idle tone indicator and digital filter information. ")


class _CvlClassIndex_Type(Unsigned32):
    """Custom type cvlClassIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10000),
    )


_CvlClassIndex_Type.__name__ = "Unsigned32"
_CvlClassIndex_Object = MibTableColumn
cvlClassIndex = _CvlClassIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 1, 1, 1, 1),
    _CvlClassIndex_Type()
)
cvlClassIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvlClassIndex.setStatus("current")
if mibBuilder.loadTexts:
    cvlClassIndex.setDescription("An arbitrary integer which increases monotonically to index the cvlClassTable. ")


class _CvlClassName_Type(SnmpAdminString):
    """Custom type cvlClassName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 19),
    )


_CvlClassName_Type.__name__ = "SnmpAdminString"
_CvlClassName_Object = MibTableColumn
cvlClassName = _CvlClassName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 1, 1, 1, 2),
    _CvlClassName_Type()
)
cvlClassName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvlClassName.setStatus("current")
if mibBuilder.loadTexts:
    cvlClassName.setDescription("The object reflects the voice class name.")


class _CvlDigitalFilter_Type(Integer32):
    """Custom type cvlDigitalFilter based on Integer32"""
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
        *(("digitalFilterNone", 0),
          ("digitalFilter1950HZ", 1),
          ("digitalFilter2175HZ", 2))
    )


_CvlDigitalFilter_Type.__name__ = "Integer32"
_CvlDigitalFilter_Object = MibTableColumn
cvlDigitalFilter = _CvlDigitalFilter_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 1, 1, 1, 3),
    _CvlDigitalFilter_Type()
)
cvlDigitalFilter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvlDigitalFilter.setStatus("current")
if mibBuilder.loadTexts:
    cvlDigitalFilter.setDescription("This object reflects which tone frequency should be filtered out from radio input. ")


class _CvlGuardToneFreq_Type(VoiceFrequency):
    """Custom type cvlGuardToneFreq based on VoiceFrequency"""
    defaultValue = 0


_CvlGuardToneFreq_Type.__name__ = "VoiceFrequency"
_CvlGuardToneFreq_Object = MibTableColumn
cvlGuardToneFreq = _CvlGuardToneFreq_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 1, 1, 1, 4),
    _CvlGuardToneFreq_Type()
)
cvlGuardToneFreq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvlGuardToneFreq.setStatus("current")
if mibBuilder.loadTexts:
    cvlGuardToneFreq.setDescription("This object reflects the guard/idle tone frequency between 1-4000 HZ. If there is no guard/idle tone configured for this voice class, cvlGuardToneFreq has value 0. ")


class _CvlGuardToneAmp_Type(VoiceAmplitude):
    """Custom type cvlGuardToneAmp based on VoiceAmplitude"""
    defaultValue = 0


_CvlGuardToneAmp_Type.__name__ = "VoiceAmplitude"
_CvlGuardToneAmp_Object = MibTableColumn
cvlGuardToneAmp = _CvlGuardToneAmp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 1, 1, 1, 5),
    _CvlGuardToneAmp_Type()
)
cvlGuardToneAmp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvlGuardToneAmp.setStatus("current")
if mibBuilder.loadTexts:
    cvlGuardToneAmp.setDescription("This object reflects the guard/idle tone amplitude in dbm. ")


class _CvlIdleToneFlag_Type(TruthValue):
    """Custom type cvlIdleToneFlag based on TruthValue"""
    defaultValue = 2


_CvlIdleToneFlag_Type.__name__ = "TruthValue"
_CvlIdleToneFlag_Object = MibTableColumn
cvlIdleToneFlag = _CvlIdleToneFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 1, 1, 1, 6),
    _CvlIdleToneFlag_Type()
)
cvlIdleToneFlag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvlIdleToneFlag.setStatus("current")
if mibBuilder.loadTexts:
    cvlIdleToneFlag.setDescription("This object reflects this voice class has guard/idle tone configured. true means guard tone and false means idle tone. ")
_CvlSignalToneTable_Object = MibTable
cvlSignalToneTable = _CvlSignalToneTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cvlSignalToneTable.setStatus("current")
if mibBuilder.loadTexts:
    cvlSignalToneTable.setDescription("The table contains the LMR injected tone information and playout sequence for voice class tone signal. The tones with same cvlSignalToneGroupIndex will be played out in ascending order of the cvlSignalToneIndex. ")
_CvlSignalToneEntry_Object = MibTableRow
cvlSignalToneEntry = _CvlSignalToneEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 1, 2, 1)
)
cvlSignalToneEntry.setIndexNames(
    (0, "CISCO-VOICE-LMR-MIB", "cvlSignalToneGroupIndex"),
    (0, "CISCO-VOICE-LMR-MIB", "cvlSignalToneIndex"),
)
if mibBuilder.loadTexts:
    cvlSignalToneEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvlSignalToneEntry.setDescription("An entry in the table, containing information about a single tone.")


class _CvlSignalToneGroupIndex_Type(Unsigned32):
    """Custom type cvlSignalToneGroupIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10000),
    )


_CvlSignalToneGroupIndex_Type.__name__ = "Unsigned32"
_CvlSignalToneGroupIndex_Object = MibTableColumn
cvlSignalToneGroupIndex = _CvlSignalToneGroupIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 1, 2, 1, 1),
    _CvlSignalToneGroupIndex_Type()
)
cvlSignalToneGroupIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvlSignalToneGroupIndex.setStatus("current")
if mibBuilder.loadTexts:
    cvlSignalToneGroupIndex.setDescription("This object reflects a group of tones. The tones with same cvlSignalToneGroupIndex will be played out in ascending order of the cvlSignalToneIndex. ")


class _CvlSignalToneIndex_Type(Unsigned32):
    """Custom type cvlSignalToneIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_CvlSignalToneIndex_Type.__name__ = "Unsigned32"
_CvlSignalToneIndex_Object = MibTableColumn
cvlSignalToneIndex = _CvlSignalToneIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 1, 2, 1, 2),
    _CvlSignalToneIndex_Type()
)
cvlSignalToneIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvlSignalToneIndex.setStatus("current")
if mibBuilder.loadTexts:
    cvlSignalToneIndex.setDescription("This object reflects the tone playout sequence in ascending order of the index for the tones with same cvlSignalToneGroupIndex value. ")


class _CvlSignalToneName_Type(SnmpAdminString):
    """Custom type cvlSignalToneName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 19),
    )


_CvlSignalToneName_Type.__name__ = "SnmpAdminString"
_CvlSignalToneName_Object = MibTableColumn
cvlSignalToneName = _CvlSignalToneName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 1, 2, 1, 3),
    _CvlSignalToneName_Type()
)
cvlSignalToneName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvlSignalToneName.setStatus("current")
if mibBuilder.loadTexts:
    cvlSignalToneName.setDescription("The object reflects the tone signal class name.")
_CvlSignalToneFreq_Type = VoiceFrequency
_CvlSignalToneFreq_Object = MibTableColumn
cvlSignalToneFreq = _CvlSignalToneFreq_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 1, 2, 1, 4),
    _CvlSignalToneFreq_Type()
)
cvlSignalToneFreq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvlSignalToneFreq.setStatus("current")
if mibBuilder.loadTexts:
    cvlSignalToneFreq.setDescription("This object reflects the tone frequency in HZ. If the value is 0 then no tone will be played out and can be used to provide pause during a sequence of tones. ")
_CvlSignalToneAmp_Type = VoiceAmplitude
_CvlSignalToneAmp_Object = MibTableColumn
cvlSignalToneAmp = _CvlSignalToneAmp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 1, 2, 1, 5),
    _CvlSignalToneAmp_Type()
)
cvlSignalToneAmp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvlSignalToneAmp.setStatus("current")
if mibBuilder.loadTexts:
    cvlSignalToneAmp.setDescription("This object reflects the signal tone amplitude in dbm.")
_CvlSignalToneDur_Type = LmrToneDuration
_CvlSignalToneDur_Object = MibTableColumn
cvlSignalToneDur = _CvlSignalToneDur_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 1, 2, 1, 6),
    _CvlSignalToneDur_Type()
)
cvlSignalToneDur.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvlSignalToneDur.setStatus("current")
if mibBuilder.loadTexts:
    cvlSignalToneDur.setDescription("This object reflects the signal tone duration.")
_CvlMIBConformance_ObjectIdentity = ObjectIdentity
cvlMIBConformance = _CvlMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 2)
)
_CvlMIBCompliances_ObjectIdentity = ObjectIdentity
cvlMIBCompliances = _CvlMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 2, 1)
)
_CvlMIBGroups_ObjectIdentity = ObjectIdentity
cvlMIBGroups = _CvlMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 2, 2)
)

# Managed Objects groups

cvlToneClassGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 2, 2, 1)
)
cvlToneClassGroup.setObjects(
      *(("CISCO-VOICE-LMR-MIB", "cvlClassName"),
        ("CISCO-VOICE-LMR-MIB", "cvlDigitalFilter"),
        ("CISCO-VOICE-LMR-MIB", "cvlGuardToneFreq"),
        ("CISCO-VOICE-LMR-MIB", "cvlGuardToneAmp"),
        ("CISCO-VOICE-LMR-MIB", "cvlIdleToneFlag"))
)
if mibBuilder.loadTexts:
    cvlToneClassGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvlToneClassGroup.setDescription("A collection of objects that provide info applicable to digital notch filter or guard/idle tone. ")

cvlToneSignalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 2, 2, 2)
)
cvlToneSignalGroup.setObjects(
      *(("CISCO-VOICE-LMR-MIB", "cvlSignalToneName"),
        ("CISCO-VOICE-LMR-MIB", "cvlSignalToneFreq"),
        ("CISCO-VOICE-LMR-MIB", "cvlSignalToneAmp"),
        ("CISCO-VOICE-LMR-MIB", "cvlSignalToneDur"))
)
if mibBuilder.loadTexts:
    cvlToneSignalGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvlToneSignalGroup.setDescription("A collection of objects that provide info applicable to either wake-up tone, function selection or pause between tones. It also provides the info about the playout sequence of the tones. ")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cvlMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 2, 1, 1)
)
cvlMIBCompliance.setObjects(
      *(("CISCO-VOICE-LMR-MIB", "cvlToneClassGroup"),
        ("CISCO-VOICE-LMR-MIB", "cvlToneSignalGroup"))
)
if mibBuilder.loadTexts:
    cvlMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvlMIBCompliance.setDescription("The compliance statements for the Cisco Land Mobile Radio (LMR) MIB. ")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VOICE-LMR-MIB",
    **{"VoiceFrequency": VoiceFrequency,
       "VoiceAmplitude": VoiceAmplitude,
       "LmrToneDuration": LmrToneDuration,
       "ciscoVoiceLmrMIB": ciscoVoiceLmrMIB,
       "cvlMIBObjects": cvlMIBObjects,
       "cvlToneObjects": cvlToneObjects,
       "cvlClassTable": cvlClassTable,
       "cvlClassEntry": cvlClassEntry,
       "cvlClassIndex": cvlClassIndex,
       "cvlClassName": cvlClassName,
       "cvlDigitalFilter": cvlDigitalFilter,
       "cvlGuardToneFreq": cvlGuardToneFreq,
       "cvlGuardToneAmp": cvlGuardToneAmp,
       "cvlIdleToneFlag": cvlIdleToneFlag,
       "cvlSignalToneTable": cvlSignalToneTable,
       "cvlSignalToneEntry": cvlSignalToneEntry,
       "cvlSignalToneGroupIndex": cvlSignalToneGroupIndex,
       "cvlSignalToneIndex": cvlSignalToneIndex,
       "cvlSignalToneName": cvlSignalToneName,
       "cvlSignalToneFreq": cvlSignalToneFreq,
       "cvlSignalToneAmp": cvlSignalToneAmp,
       "cvlSignalToneDur": cvlSignalToneDur,
       "cvlMIBConformance": cvlMIBConformance,
       "cvlMIBCompliances": cvlMIBCompliances,
       "cvlMIBCompliance": cvlMIBCompliance,
       "cvlMIBGroups": cvlMIBGroups,
       "cvlToneClassGroup": cvlToneClassGroup,
       "cvlToneSignalGroup": cvlToneSignalGroup}
)
