# SNMP MIB module (CISCO-VOICE-TONE-CADENCE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VOICE-TONE-CADENCE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:16:49 2026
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

(CVoiceTonePlanIndex,
 cmgwIndex) = mibBuilder.importSymbols(
    "CISCO-MEDIA-GATEWAY-MIB",
    "CVoiceTonePlanIndex",
    "cmgwIndex")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(CountryCode,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CountryCode")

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

ciscoVoiceToneCadenceMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 356)
)
if mibBuilder.loadTexts:
    ciscoVoiceToneCadenceMIB.setRevisions(
        ("2003-05-28 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoVoiceToneCadenceMIB.setLastUpdated("200305280000Z")
if mibBuilder.loadTexts:
    ciscoVoiceToneCadenceMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVoiceToneCadenceMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-voice-gateway@cisco.com")
if mibBuilder.loadTexts:
    ciscoVoiceToneCadenceMIB.setDescription("The MIB defines the attributes of the programmable tones specified in ITU-T E.180 Supplement 2. Each country has its own regulation to the generation and detection of the call progressing tones such as dial tone, busy tone, ring back tone. The tone attributes are programmable, for example frequency, amplitude, cadence and duration of the tone.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CToneFrequency(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )

    if mibBuilder.loadTexts:
        description = "This Textual Convention defines frequency of the programmable tone to be played or detected. The format of frequency of the programmable tone is based on ITU E.180 Supplement 2. The frequency octet string is a combination of Frequency Expression, frequency conjuncture and frequency delimiter. Frequency Expression - The frequency expression is a single numeric value or a string of numeric values with the notation '+' or '/'. The numeric values are the frequency's decimal values in Hz. '+' - frequency conjuncture. The Frequency Expression to the left and to the right of this notation are emitted simultaneously. '/' - frequency delimiter. The Frequency Expression to the left of this notation is emitted before the Frequency Expression to the right. For example, the Payphone Recognition Tone of Australia is '1100+1750/750+1450', which means frequency 1100Hz and 1750Hz are emitted simultaneously, stopped for a period of time, followed by the simultaneously emission of 750Hz and 1450Hz. "
    if mibBuilder.loadTexts:
        reference = "ITU E.180 Supplement 2 - Various Tones Used In National Network."


class CToneAmplitude(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(2, 64),
    )

    if mibBuilder.loadTexts:
        description = "This Textual Convention defines amplitude expression of the programmable tone to be played or detected. This textual convention is a combination of Amplitude Expression, Amplitude conjuncture and Amplitude delimiter. Amplitude Expression - The amplitude expression is a single numeric value or a string of numeric values with the notation '+' or '/'. The numeric values are the amplitude's decimal values in dBm. The numeric values are usually negative. '+' - Amplitude conjuncture. The Amplitude Expression to the left and to the right of this notation are emitted simultaneously. The Amplitude Expression preceded this notation is the amplitude expression of the Frequency Expression preceded '+'. The Amplitude Expression followed this notation is the amplitude expression of the Frequency Expression followed '+'. '/' - Amplitude delimiter. The Amplitude Expression to the left of this notation is emitted before the Amplitude Expression to the right. The Amplitude Expression preceded this notation is the amplitude expression of the Frequency Expression preceded '/'. The Amplitude Expression followed this notation is the amplitude expression of the Frequency Expression followed '/'. For example, the amplitude of USA Recall Dial Tone is '-10+-10' and the frequency is '350+440'. It means amplitude of the both frequencies 350Hz and 440Hz are emitted simultaneously, each with amplitude expression -10 dBm."
    if mibBuilder.loadTexts:
        reference = "ITU E.180/Q.35 - Technical Characteristic of Tones for the Telephone Service."


class CToneCadence(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(3, 64),
    )

    if mibBuilder.loadTexts:
        description = "This Textual Convention defines cadence of the programmable tone to be played or detected. The format of cadence of the programmable tone is based on ITU E.180 Supplement 2. Cadence string consists of cadence units, digits, keywords and special characters. Cadence Units are digits where each unit is one second. No space is allowed in the cadence string. The keywords are 'on', 'off', 'CYCLES' and 'CONTINUOUS'. The special characters are '-', '*', '(', ')' and ','. 'on' - The number preceded this keyword is the duration of emission in second. 'off' - The number preceded this keyword is the duration of absence in second. 'CONTINUOUS' - The frequencies are sent out and stayed on indefinitely. An on-off Period is either the keyword 'CONTINUOUS' or a Cadence Unit followed by the keyword 'ON' or 'OFF'. '-' - Separator. It separates multiple on-off Periods. A Cadence List is a sequence of on-off Periods separated by the special character '-'. 'CYCLES' - When preceded by special character ',' and a number X, the Cadence List before the special character ',' is repeated X times. Cadence List - The parentheses are delimiters. It is used for the repetition. The entire Cadence List in the parentheses is to be repeated. Without the delimiter, only the first On-off Period is repeated. '*' - Repetition. When preceded by a number X, the On-off Period or the parenthesized Cadence List is to be repeated X times. ',' - Terminator. It terminates a Cadence List and announces the presence of the keyword, 'CYCLES'. When followed by a number X and then the keyword 'CYCLES', the preceded Cadence List is repeated X times For example, in United States, the cadence of confirmation tone is '3*100on-2*100off', the cadence of dial tone is '3*(100on-100off)-CONTINUOUS'. In United Kingdom, the cadence of payphone tone is '200on-200off-200on-200off'. Any thing other then the above notation is not supported. "
    if mibBuilder.loadTexts:
        reference = "ITU E.180 Supplement 2 - Various Tones Used In National Network."


# MIB Managed Objects in the order of their OIDs

_CiscoVoiceToneCadenceMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoVoiceToneCadenceMIBNotifs = _CiscoVoiceToneCadenceMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 356, 0)
)
_CiscoVoiceToneCadenceMIBObjects_ObjectIdentity = ObjectIdentity
ciscoVoiceToneCadenceMIBObjects = _CiscoVoiceToneCadenceMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 356, 1)
)
_CVoiceToneCadenceConfig_ObjectIdentity = ObjectIdentity
cVoiceToneCadenceConfig = _CVoiceToneCadenceConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 356, 1, 1)
)
_CvtcTonePlanTable_Object = MibTable
cvtcTonePlanTable = _CvtcTonePlanTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 356, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cvtcTonePlanTable.setStatus("current")
if mibBuilder.loadTexts:
    cvtcTonePlanTable.setReference("ITU E.180 Supplement 2 - Various Tones Used In National Network.")
if mibBuilder.loadTexts:
    cvtcTonePlanTable.setDescription("This table contains the configuration of tone plans for the programmable tones in different countries.")
_CvtcTonePlanEntry_Object = MibTableRow
cvtcTonePlanEntry = _CvtcTonePlanEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 356, 1, 1, 1, 1)
)
cvtcTonePlanEntry.setIndexNames(
    (0, "CISCO-MEDIA-GATEWAY-MIB", "cmgwIndex"),
    (0, "CISCO-VOICE-TONE-CADENCE-MIB", "cvtcTonePlanId"),
)
if mibBuilder.loadTexts:
    cvtcTonePlanEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvtcTonePlanEntry.setDescription("An entry represents one tone plan which defines attributes of the programmable tones for a country. Each country can have more than one tone plans with different version. Each entry should have the unique combination of cvtcTonePlanCountry and cvtcTonePlanVersion. There are some system built-in tone plans. The built-in tone plans will be populated by the system automatically at the system start-up. They can not be created, deleted or modified by user. When an entry is created, the following objects must be provided: cvtcTonePlanCountry, cvtcTonePlanVersion, cvtcTonePlanFileName When an entry is active, it can not be modified. A system built-in tone plan can not be deleted. Only the entries added by user can be deleted.")
_CvtcTonePlanId_Type = CVoiceTonePlanIndex
_CvtcTonePlanId_Object = MibTableColumn
cvtcTonePlanId = _CvtcTonePlanId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 356, 1, 1, 1, 1, 1),
    _CvtcTonePlanId_Type()
)
cvtcTonePlanId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvtcTonePlanId.setStatus("current")
if mibBuilder.loadTexts:
    cvtcTonePlanId.setDescription("This object uniquely identifies the tone plan in the table.")
_CvtcTonePlanVifCount_Type = Gauge32
_CvtcTonePlanVifCount_Object = MibTableColumn
cvtcTonePlanVifCount = _CvtcTonePlanVifCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 356, 1, 1, 1, 1, 2),
    _CvtcTonePlanVifCount_Type()
)
cvtcTonePlanVifCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvtcTonePlanVifCount.setStatus("current")
if mibBuilder.loadTexts:
    cvtcTonePlanVifCount.setDescription("This object indicates the number of voice interfaces are using the tone plan.")
_CvtcTonePlanCountry_Type = CountryCode
_CvtcTonePlanCountry_Object = MibTableColumn
cvtcTonePlanCountry = _CvtcTonePlanCountry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 356, 1, 1, 1, 1, 3),
    _CvtcTonePlanCountry_Type()
)
cvtcTonePlanCountry.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvtcTonePlanCountry.setStatus("current")
if mibBuilder.loadTexts:
    cvtcTonePlanCountry.setReference("ITU E.180 Supplement 2. ISO-3166 Country Code. ")
if mibBuilder.loadTexts:
    cvtcTonePlanCountry.setDescription("This object specifies the country code (defined in ISO-3166) of the country that the tone plan is used for. The country specified by the country code should be registered in ITU E.180 Supplement 2. Any other entry in this table may have the identical country code, but the combination of cvtcTonePlanCountry and cvtcTonePlanVersion must be unique.")


class _CvtcTonePlanVersion_Type(Unsigned32):
    """Custom type cvtcTonePlanVersion based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CvtcTonePlanVersion_Type.__name__ = "Unsigned32"
_CvtcTonePlanVersion_Object = MibTableColumn
cvtcTonePlanVersion = _CvtcTonePlanVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 356, 1, 1, 1, 1, 4),
    _CvtcTonePlanVersion_Type()
)
cvtcTonePlanVersion.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvtcTonePlanVersion.setStatus("current")
if mibBuilder.loadTexts:
    cvtcTonePlanVersion.setDescription("This object specifies the version of the tone plan for a country. One country may have many tone plans, therefore they may have the same country name, but the combination of cvtcTonePlanCountry and cvtcTonePlanVersion must be unique.")


class _CvtcTonePlanFileName_Type(SnmpAdminString):
    """Custom type cvtcTonePlanFileName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CvtcTonePlanFileName_Type.__name__ = "SnmpAdminString"
_CvtcTonePlanFileName_Object = MibTableColumn
cvtcTonePlanFileName = _CvtcTonePlanFileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 356, 1, 1, 1, 1, 5),
    _CvtcTonePlanFileName_Type()
)
cvtcTonePlanFileName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvtcTonePlanFileName.setStatus("current")
if mibBuilder.loadTexts:
    cvtcTonePlanFileName.setDescription("This object specifies the valid file name stored on the media gateway's harddisk. The tone plan file can be transferred to the media gateway via FTP text file transfer mechanism. When creating a conceptual row, the tone plan file must be transferred to the media gateway already. If the entry is a built-in tone plan predefined in system, then this object will have the value of 'BUILT-IN'. Other provision-able tone plan files are not allowed to have the string 'BUILT-IN' as their names.")
_CvtcTonePlanStorageType_Type = StorageType
_CvtcTonePlanStorageType_Object = MibTableColumn
cvtcTonePlanStorageType = _CvtcTonePlanStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 356, 1, 1, 1, 1, 6),
    _CvtcTonePlanStorageType_Type()
)
cvtcTonePlanStorageType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvtcTonePlanStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cvtcTonePlanStorageType.setDescription("This object specifies the storage type for this conceptual row. If this conceptual row represents a system built-in tone plan, the value of this object is readOnly (5). If this conceptual row represents an user defined tone plan, the value of this object is nonVolatile (3). The built-in tone plans will be added by the system automatically at the system start-up. They can not be added, deleted or modified by user.")
_CvtcTonePlanRowStatus_Type = RowStatus
_CvtcTonePlanRowStatus_Object = MibTableColumn
cvtcTonePlanRowStatus = _CvtcTonePlanRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 356, 1, 1, 1, 1, 7),
    _CvtcTonePlanRowStatus_Type()
)
cvtcTonePlanRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvtcTonePlanRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cvtcTonePlanRowStatus.setDescription("The entries for The system built-in tone plans will be added by the system at start-up, they can not be added, modified or deleted by user.")
_CvtcToneIdTable_Object = MibTable
cvtcToneIdTable = _CvtcToneIdTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 356, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cvtcToneIdTable.setStatus("current")
if mibBuilder.loadTexts:
    cvtcToneIdTable.setDescription("This table contains the identification of the programmable tones.")
_CvtcToneIdEntry_Object = MibTableRow
cvtcToneIdEntry = _CvtcToneIdEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 356, 1, 1, 2, 1)
)
cvtcToneIdEntry.setIndexNames(
    (0, "CISCO-MEDIA-GATEWAY-MIB", "cmgwIndex"),
    (0, "CISCO-VOICE-TONE-CADENCE-MIB", "cvtcToneId"),
)
if mibBuilder.loadTexts:
    cvtcToneIdEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvtcToneIdEntry.setDescription("An entry represents the identification for one programmable tone in a tone plan.")


class _CvtcToneId_Type(Unsigned32):
    """Custom type cvtcToneId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CvtcToneId_Type.__name__ = "Unsigned32"
_CvtcToneId_Object = MibTableColumn
cvtcToneId = _CvtcToneId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 356, 1, 1, 2, 1, 1),
    _CvtcToneId_Type()
)
cvtcToneId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvtcToneId.setStatus("current")
if mibBuilder.loadTexts:
    cvtcToneId.setDescription("This object uniquely identifies the programmable tone in a tone plan.")


class _CvtcToneName_Type(SnmpAdminString):
    """Custom type cvtcToneName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CvtcToneName_Type.__name__ = "SnmpAdminString"
_CvtcToneName_Object = MibTableColumn
cvtcToneName = _CvtcToneName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 356, 1, 1, 2, 1, 2),
    _CvtcToneName_Type()
)
cvtcToneName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvtcToneName.setStatus("current")
if mibBuilder.loadTexts:
    cvtcToneName.setDescription("This object specified the name of the programmable tone.")
_CvtcToneIdRowStatus_Type = RowStatus
_CvtcToneIdRowStatus_Object = MibTableColumn
cvtcToneIdRowStatus = _CvtcToneIdRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 356, 1, 1, 2, 1, 3),
    _CvtcToneIdRowStatus_Type()
)
cvtcToneIdRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvtcToneIdRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cvtcToneIdRowStatus.setDescription("The entries for ITU defined tones will be added by the system at start-up.")
_CvtcProgrammableToneTable_Object = MibTable
cvtcProgrammableToneTable = _CvtcProgrammableToneTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 356, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cvtcProgrammableToneTable.setStatus("current")
if mibBuilder.loadTexts:
    cvtcProgrammableToneTable.setDescription("This table contains the configurable attributes of the programmable tones for tone plan.")
_CvtcProgrammableToneEntry_Object = MibTableRow
cvtcProgrammableToneEntry = _CvtcProgrammableToneEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 356, 1, 1, 3, 1)
)
cvtcProgrammableToneEntry.setIndexNames(
    (0, "CISCO-MEDIA-GATEWAY-MIB", "cmgwIndex"),
    (0, "CISCO-VOICE-TONE-CADENCE-MIB", "cvtcTonePlanId"),
    (0, "CISCO-VOICE-TONE-CADENCE-MIB", "cvtcToneId"),
)
if mibBuilder.loadTexts:
    cvtcProgrammableToneEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvtcProgrammableToneEntry.setReference("ITU E.180 Supplement 2 - Various Tones Used In National Network.")
if mibBuilder.loadTexts:
    cvtcProgrammableToneEntry.setDescription("An entry represents the configurable attributes for one programmable tone in a tone plan. The tone attributes are specified in ITU E.180 Supplement 2.")
_CvtcProgrammableToneFrequency_Type = CToneFrequency
_CvtcProgrammableToneFrequency_Object = MibTableColumn
cvtcProgrammableToneFrequency = _CvtcProgrammableToneFrequency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 356, 1, 1, 3, 1, 1),
    _CvtcProgrammableToneFrequency_Type()
)
cvtcProgrammableToneFrequency.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvtcProgrammableToneFrequency.setStatus("current")
if mibBuilder.loadTexts:
    cvtcProgrammableToneFrequency.setReference("ITU E.180 Supplement 2 - Various Tones Used In National Network.")
if mibBuilder.loadTexts:
    cvtcProgrammableToneFrequency.setDescription("This object specified the frequency of the tone to be played or detected.")
_CvtcProgrammableToneAmplitude_Type = CToneAmplitude
_CvtcProgrammableToneAmplitude_Object = MibTableColumn
cvtcProgrammableToneAmplitude = _CvtcProgrammableToneAmplitude_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 356, 1, 1, 3, 1, 2),
    _CvtcProgrammableToneAmplitude_Type()
)
cvtcProgrammableToneAmplitude.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvtcProgrammableToneAmplitude.setStatus("current")
if mibBuilder.loadTexts:
    cvtcProgrammableToneAmplitude.setReference("ITU E.180/Q.35 - Technical Characteristic of Tones for the Telephone Service.")
if mibBuilder.loadTexts:
    cvtcProgrammableToneAmplitude.setDescription("This object specified the amplitude expression of the tone to be played or detected.")
_CvtcProgrammableToneCadence_Type = CToneCadence
_CvtcProgrammableToneCadence_Object = MibTableColumn
cvtcProgrammableToneCadence = _CvtcProgrammableToneCadence_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 356, 1, 1, 3, 1, 3),
    _CvtcProgrammableToneCadence_Type()
)
cvtcProgrammableToneCadence.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvtcProgrammableToneCadence.setStatus("current")
if mibBuilder.loadTexts:
    cvtcProgrammableToneCadence.setReference("ITU E.180 Supplement 2 - Various Tones Used In National Network.")
if mibBuilder.loadTexts:
    cvtcProgrammableToneCadence.setDescription("This object specified the cadence of the tone to be played or detected.")


class _CvtcProgrammableToneDuration_Type(Unsigned32):
    """Custom type cvtcProgrammableToneDuration based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CvtcProgrammableToneDuration_Type.__name__ = "Unsigned32"
_CvtcProgrammableToneDuration_Object = MibTableColumn
cvtcProgrammableToneDuration = _CvtcProgrammableToneDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 356, 1, 1, 3, 1, 4),
    _CvtcProgrammableToneDuration_Type()
)
cvtcProgrammableToneDuration.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvtcProgrammableToneDuration.setStatus("current")
if mibBuilder.loadTexts:
    cvtcProgrammableToneDuration.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cvtcProgrammableToneDuration.setReference("ITU E.180/Q.35 - Technical Characteristic of Tones for the Telephone Service.")
if mibBuilder.loadTexts:
    cvtcProgrammableToneDuration.setDescription("This object specified the duration of the tone will be played. The value of 0 indicates that the tone will be played infinitely unless interrupted.")
_CvtcProgrammableToneStorageType_Type = StorageType
_CvtcProgrammableToneStorageType_Object = MibTableColumn
cvtcProgrammableToneStorageType = _CvtcProgrammableToneStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 356, 1, 1, 3, 1, 5),
    _CvtcProgrammableToneStorageType_Type()
)
cvtcProgrammableToneStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvtcProgrammableToneStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cvtcProgrammableToneStorageType.setDescription("This object specifies the storage type for this conceptual row. If this conceptual row represents a programmable tone in a system built-in tone plan, the value of this object is permanent (4). If this conceptual row represents a programmable tone in an user defined tone plan, the value of this object is nonVolatile (3). If the value of this object is permanent (4), cvtcProgrammableToneDuration is the only object can be modified by the user.")
_CvtcProgrammableToneRowStatus_Type = RowStatus
_CvtcProgrammableToneRowStatus_Object = MibTableColumn
cvtcProgrammableToneRowStatus = _CvtcProgrammableToneRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 356, 1, 1, 3, 1, 6),
    _CvtcProgrammableToneRowStatus_Type()
)
cvtcProgrammableToneRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvtcProgrammableToneRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cvtcProgrammableToneRowStatus.setDescription("This object is used to add, delete or modify the entry of the table. When an entry is created, the following objects have to be provided: cvtcProgrammableToneFrequency, cvtcProgrammableToneAmplitude, cvtcProgrammableToneCadence. ")
_CiscoVoiceToneCadenceMIBConform_ObjectIdentity = ObjectIdentity
ciscoVoiceToneCadenceMIBConform = _CiscoVoiceToneCadenceMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 356, 3)
)
_CVoiceToneCadenceCompliances_ObjectIdentity = ObjectIdentity
cVoiceToneCadenceCompliances = _CVoiceToneCadenceCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 356, 3, 1)
)
_CVoiceToneCadenceGroups_ObjectIdentity = ObjectIdentity
cVoiceToneCadenceGroups = _CVoiceToneCadenceGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 356, 3, 2)
)

# Managed Objects groups

cvtcToneConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 356, 3, 2, 1)
)
cvtcToneConfigGroup.setObjects(
      *(("CISCO-VOICE-TONE-CADENCE-MIB", "cvtcTonePlanVifCount"),
        ("CISCO-VOICE-TONE-CADENCE-MIB", "cvtcTonePlanCountry"),
        ("CISCO-VOICE-TONE-CADENCE-MIB", "cvtcTonePlanVersion"),
        ("CISCO-VOICE-TONE-CADENCE-MIB", "cvtcTonePlanFileName"),
        ("CISCO-VOICE-TONE-CADENCE-MIB", "cvtcTonePlanStorageType"),
        ("CISCO-VOICE-TONE-CADENCE-MIB", "cvtcTonePlanRowStatus"),
        ("CISCO-VOICE-TONE-CADENCE-MIB", "cvtcToneName"),
        ("CISCO-VOICE-TONE-CADENCE-MIB", "cvtcToneIdRowStatus"),
        ("CISCO-VOICE-TONE-CADENCE-MIB", "cvtcProgrammableToneFrequency"),
        ("CISCO-VOICE-TONE-CADENCE-MIB", "cvtcProgrammableToneAmplitude"),
        ("CISCO-VOICE-TONE-CADENCE-MIB", "cvtcProgrammableToneCadence"),
        ("CISCO-VOICE-TONE-CADENCE-MIB", "cvtcProgrammableToneDuration"),
        ("CISCO-VOICE-TONE-CADENCE-MIB", "cvtcProgrammableToneStorageType"),
        ("CISCO-VOICE-TONE-CADENCE-MIB", "cvtcProgrammableToneRowStatus"))
)
if mibBuilder.loadTexts:
    cvtcToneConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvtcToneConfigGroup.setDescription("The collection of objects providing programmable tones and tone plans. ")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cVoiceToneCadenceCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 356, 3, 1, 1)
)
cVoiceToneCadenceCompliance.setObjects(
    ("CISCO-VOICE-TONE-CADENCE-MIB", "cvtcToneConfigGroup")
)
if mibBuilder.loadTexts:
    cVoiceToneCadenceCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cVoiceToneCadenceCompliance.setDescription("The compliance statement for entities which implement the CISCO-VOICE-TONE-CADENCE-MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VOICE-TONE-CADENCE-MIB",
    **{"CToneFrequency": CToneFrequency,
       "CToneAmplitude": CToneAmplitude,
       "CToneCadence": CToneCadence,
       "ciscoVoiceToneCadenceMIB": ciscoVoiceToneCadenceMIB,
       "ciscoVoiceToneCadenceMIBNotifs": ciscoVoiceToneCadenceMIBNotifs,
       "ciscoVoiceToneCadenceMIBObjects": ciscoVoiceToneCadenceMIBObjects,
       "cVoiceToneCadenceConfig": cVoiceToneCadenceConfig,
       "cvtcTonePlanTable": cvtcTonePlanTable,
       "cvtcTonePlanEntry": cvtcTonePlanEntry,
       "cvtcTonePlanId": cvtcTonePlanId,
       "cvtcTonePlanVifCount": cvtcTonePlanVifCount,
       "cvtcTonePlanCountry": cvtcTonePlanCountry,
       "cvtcTonePlanVersion": cvtcTonePlanVersion,
       "cvtcTonePlanFileName": cvtcTonePlanFileName,
       "cvtcTonePlanStorageType": cvtcTonePlanStorageType,
       "cvtcTonePlanRowStatus": cvtcTonePlanRowStatus,
       "cvtcToneIdTable": cvtcToneIdTable,
       "cvtcToneIdEntry": cvtcToneIdEntry,
       "cvtcToneId": cvtcToneId,
       "cvtcToneName": cvtcToneName,
       "cvtcToneIdRowStatus": cvtcToneIdRowStatus,
       "cvtcProgrammableToneTable": cvtcProgrammableToneTable,
       "cvtcProgrammableToneEntry": cvtcProgrammableToneEntry,
       "cvtcProgrammableToneFrequency": cvtcProgrammableToneFrequency,
       "cvtcProgrammableToneAmplitude": cvtcProgrammableToneAmplitude,
       "cvtcProgrammableToneCadence": cvtcProgrammableToneCadence,
       "cvtcProgrammableToneDuration": cvtcProgrammableToneDuration,
       "cvtcProgrammableToneStorageType": cvtcProgrammableToneStorageType,
       "cvtcProgrammableToneRowStatus": cvtcProgrammableToneRowStatus,
       "ciscoVoiceToneCadenceMIBConform": ciscoVoiceToneCadenceMIBConform,
       "cVoiceToneCadenceCompliances": cVoiceToneCadenceCompliances,
       "cVoiceToneCadenceCompliance": cVoiceToneCadenceCompliance,
       "cVoiceToneCadenceGroups": cVoiceToneCadenceGroups,
       "cvtcToneConfigGroup": cvtcToneConfigGroup}
)
