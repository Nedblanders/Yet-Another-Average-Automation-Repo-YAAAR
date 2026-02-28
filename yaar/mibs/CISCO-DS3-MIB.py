# SNMP MIB module (CISCO-DS3-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-DS3-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:13:37 2026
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

ciscoDs3MIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 132)
)
if mibBuilder.loadTexts:
    ciscoDs3MIB.setRevisions(
        ("2002-05-21 00:00",
         "2001-08-31 00:00",
         "2000-10-10 00:00",
         "2000-02-28 00:00")
    )
if mibBuilder.loadTexts:
    ciscoDs3MIB.setLastUpdated("200205210000Z")
if mibBuilder.loadTexts:
    ciscoDs3MIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoDs3MIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoDs3MIB.setDescription("The MIB module to describe DS3 line objects. This is an extension to the standard DS3 MIB(RFC 2496).")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoDs3MIBObjects_ObjectIdentity = ObjectIdentity
ciscoDs3MIBObjects = _CiscoDs3MIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1)
)
_Cds3Config_ObjectIdentity = ObjectIdentity
cds3Config = _Cds3Config_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 1)
)
_Cds3ConfigTable_Object = MibTable
cds3ConfigTable = _Cds3ConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cds3ConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cds3ConfigTable.setDescription("The DS3 Configuration table. The table has objects for configuring a T3/E3 line.")
_Cds3ConfigEntry_Object = MibTableRow
cds3ConfigEntry = _Cds3ConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 1, 1, 1)
)
cds3ConfigEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cds3ConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cds3ConfigEntry.setDescription("An entry in the table. There is an entry for each available T3/E3 line, with an ifType value of 'ds3'(30). By default, lines are disabled. 'ifAdmin' from ifTable must be used to up the line. The objects in this table can be modified only when the line is up.")


class _Cds3LineType_Type(Integer32):
    """Custom type cds3LineType based on Integer32"""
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
              12,
              13,
              14,
              15,
              16,
              17,
              18)
        )
    )
    namedValues = NamedValues(
        *(("ds3cbitadm", 1),
          ("ds3cbitplcp", 2),
          ("e3g832adm", 3),
          ("e3g751adm", 4),
          ("e3g751plcp", 5),
          ("ds3m23adm", 6),
          ("ds3m23plcp", 7),
          ("other", 8),
          ("dsx3M23", 9),
          ("dsx3SYNTRAN", 10),
          ("dsx3CbitParity", 11),
          ("dsx3ClearChannel", 12),
          ("e3Framed", 13),
          ("e3Plcp", 14),
          ("ds3cbitfrmronly", 15),
          ("ds3m23frmronly", 16),
          ("e3g832frmronly", 17),
          ("e3g751frmronly", 18))
    )


_Cds3LineType_Type.__name__ = "Integer32"
_Cds3LineType_Object = MibTableColumn
cds3LineType = _Cds3LineType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 1, 1, 1, 1),
    _Cds3LineType_Type()
)
cds3LineType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3LineType.setStatus("current")
if mibBuilder.loadTexts:
    cds3LineType.setReference("ANSI T1.107, ANSI T1.102, CCITT G.751, ETSI T/NA(91)18")
if mibBuilder.loadTexts:
    cds3LineType.setDescription("This variable indicates the variety of DS3 C-bit or E3 application implementing this interface. The type of interface affects the interpretation of the usage and error statistics. The rate of DS3 is 44.736 Mbps and E3 is 34.368 Mbps. The values, in sequence, describe: Following values are applicable to DS3 interfaces only. ds3cbitadm : Indicates C-BIT ADM mode ds3cbitplcp : Indicates C-BIT PLCP mode ds3m23adm : Indicates M23 ADM mode ds3m23plcp : Indicates M23 PLCP mode dsx3M23 : Refer ANSI T1.107-1988 [9] dsx3SYNTRAN : Refer ANSI T1.107-1988 [9] dsx3CbitParity : Refer ANSI T1.107-1988 [9] dsx3ClearChannel : Refer ANSI T1.107-1988 [9] ds3cbitfrmronly : Indicates C-BIT FRAMER-ONLY mode ds3m23frmronly : Indicates M23 FRAMER-ONLY mode Following values are applicable to E3 interfaces only. e3g832adm : Indicates G.832 ADM mode e3g751adm : Indicates G.751 ADM mode e3g751plcp : Indicates G.751 PLCP mode e3Framed : Refer CCITT G.751 [12] e3Plcp : Refer ETSI T/NA(91)19 [14] e3g832frmronly : Indicates G.832 FRAMER-ONLY mode e3g751frmronly : Indicates G.751 FRAMER-ONLY mode.")


class _Cds3LineAIScBitsCheck_Type(Integer32):
    """Custom type cds3LineAIScBitsCheck based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("check", 1),
          ("ignore", 2),
          ("notApplicable", 3))
    )


_Cds3LineAIScBitsCheck_Type.__name__ = "Integer32"
_Cds3LineAIScBitsCheck_Object = MibTableColumn
cds3LineAIScBitsCheck = _Cds3LineAIScBitsCheck_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 1, 1, 1, 2),
    _Cds3LineAIScBitsCheck_Type()
)
cds3LineAIScBitsCheck.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3LineAIScBitsCheck.setStatus("current")
if mibBuilder.loadTexts:
    cds3LineAIScBitsCheck.setReference("RFC2496")
if mibBuilder.loadTexts:
    cds3LineAIScBitsCheck.setDescription("When check(1) is set, then Alarm Indication Signal (AIS) is declared when '1010...'b is found and C-Bits are all zero. When ignore(2) is set, an AIS condition is declared when the '1010...'b is detected irrespective of the state of the C-Bits. Does not apply to the E3 interface. The value notApplicable(3) is used in case of the interfaces where this object is not applicable. The notApplicable(3) is not allowed in write operation.")


class _Cds3LineRcvFEACValidation_Type(Integer32):
    """Custom type cds3LineRcvFEACValidation based on Integer32"""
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
        *(("fEACCodes4Of5", 1),
          ("fEACCodes8Of10", 2),
          ("disable", 3))
    )


_Cds3LineRcvFEACValidation_Type.__name__ = "Integer32"
_Cds3LineRcvFEACValidation_Object = MibTableColumn
cds3LineRcvFEACValidation = _Cds3LineRcvFEACValidation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 1, 1, 1, 3),
    _Cds3LineRcvFEACValidation_Type()
)
cds3LineRcvFEACValidation.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3LineRcvFEACValidation.setStatus("current")
if mibBuilder.loadTexts:
    cds3LineRcvFEACValidation.setDescription("This entry specifies the FEAC (Far End Alarm and Control) code validation criteria. If 'fEACCodes4Of5' is specified, then a valid FEAC code is declared if 4 of 5 codes match. When 'fEACCodes8Of10' is specified, then a valid FEAC code is declared when 8 of 10 codes match. If disable(3) is specified, then FEAC code generation and detection is disabled. Does not apply to the E3 interface.")


class _Cds3LineOOFCriteria_Type(Integer32):
    """Custom type cds3LineOOFCriteria based on Integer32"""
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
        *(("bits3Of8", 1),
          ("bits3Of16", 2),
          ("notApplicable", 3))
    )


_Cds3LineOOFCriteria_Type.__name__ = "Integer32"
_Cds3LineOOFCriteria_Object = MibTableColumn
cds3LineOOFCriteria = _Cds3LineOOFCriteria_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 1, 1, 1, 4),
    _Cds3LineOOFCriteria_Type()
)
cds3LineOOFCriteria.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3LineOOFCriteria.setStatus("current")
if mibBuilder.loadTexts:
    cds3LineOOFCriteria.setDescription("This entry specifies the out of frame(OOF) decision criteria. If 'bits3Of8' is specified then an OOF condition is declared if at least 3 of 8 framing bits are in error. When 'bits3Of16' is specified then OOF is declared if 3 of 16 framing bits are found to be in error. OOF is declared when errors are detected in the framing octets for four consecutive frames. This object does not apply to E3 interface. The value notApplicable(3) is used in case of the interfaces where this object is not applicable. The notApplicable(3) is not allowed in write operation.")


class _Cds3TraceToTransmit_Type(DisplayString):
    """Custom type cds3TraceToTransmit based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 16),
    )


_Cds3TraceToTransmit_Type.__name__ = "DisplayString"
_Cds3TraceToTransmit_Object = MibTableColumn
cds3TraceToTransmit = _Cds3TraceToTransmit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 1, 1, 1, 5),
    _Cds3TraceToTransmit_Type()
)
cds3TraceToTransmit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3TraceToTransmit.setStatus("current")
if mibBuilder.loadTexts:
    cds3TraceToTransmit.setReference("GR-253-CORE")
if mibBuilder.loadTexts:
    cds3TraceToTransmit.setDescription("Transmitted G.832 Trail Trace string.")


class _Cds3TraceToExpect_Type(DisplayString):
    """Custom type cds3TraceToExpect based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 16),
    )


_Cds3TraceToExpect_Type.__name__ = "DisplayString"
_Cds3TraceToExpect_Object = MibTableColumn
cds3TraceToExpect = _Cds3TraceToExpect_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 1, 1, 1, 6),
    _Cds3TraceToExpect_Type()
)
cds3TraceToExpect.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3TraceToExpect.setStatus("current")
if mibBuilder.loadTexts:
    cds3TraceToExpect.setReference("GR-253-CORE")
if mibBuilder.loadTexts:
    cds3TraceToExpect.setDescription("G.832 Trail Trace string that is expected to be received from the other end.")


class _Cds3TraceAlarm_Type(Integer32):
    """Custom type cds3TraceAlarm based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("noAlarm", 1),
          ("traceFailure", 2))
    )


_Cds3TraceAlarm_Type.__name__ = "Integer32"
_Cds3TraceAlarm_Object = MibTableColumn
cds3TraceAlarm = _Cds3TraceAlarm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 1, 1, 1, 7),
    _Cds3TraceAlarm_Type()
)
cds3TraceAlarm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3TraceAlarm.setStatus("current")
if mibBuilder.loadTexts:
    cds3TraceAlarm.setReference("GR-253-CORE")
if mibBuilder.loadTexts:
    cds3TraceAlarm.setDescription("The value of this object is set to traceFailure(2) when DS3 line receives a trace does not match the 'cds3TraceToExpect'.")


class _Cds3InternalEqualizer_Type(Integer32):
    """Custom type cds3InternalEqualizer based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("use", 1),
          ("byPass", 2))
    )


_Cds3InternalEqualizer_Type.__name__ = "Integer32"
_Cds3InternalEqualizer_Object = MibTableColumn
cds3InternalEqualizer = _Cds3InternalEqualizer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 1, 1, 1, 8),
    _Cds3InternalEqualizer_Type()
)
cds3InternalEqualizer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3InternalEqualizer.setStatus("current")
if mibBuilder.loadTexts:
    cds3InternalEqualizer.setDescription("This variable indicates whether the internal equalizer is being used or bypassed. Set this value depending on the line equipment to which the receiver is attached. Possible values are : use(1) : Use the internal equalizer byPass(2) : bypass internal equalizer(use external equalizer). This option allows easy interfacing of the device into systems already utilizing the external equalizers.")


class _Cds3NearEndLineLoopbackStatus_Type(Unsigned32):
    """Custom type cds3NearEndLineLoopbackStatus based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3NearEndLineLoopbackStatus_Type.__name__ = "Unsigned32"
_Cds3NearEndLineLoopbackStatus_Object = MibTableColumn
cds3NearEndLineLoopbackStatus = _Cds3NearEndLineLoopbackStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 1, 1, 1, 9),
    _Cds3NearEndLineLoopbackStatus_Type()
)
cds3NearEndLineLoopbackStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3NearEndLineLoopbackStatus.setStatus("current")
if mibBuilder.loadTexts:
    cds3NearEndLineLoopbackStatus.setDescription("Indicates the loopback status of the near end DS1 on this DS3 when loopback request is indicated. Following table lists the mapping of Bit position to DS1 or DS3 lines and the value. Bit Position Line number value ---------------------------------------- 0 DS3 Line 0 = no loop(loop down) 1 = loop(loop up) 1 DS1 line 1 0 = loop down 1 = loop up 2 DS1 line 2 0 = loop down 1 = loop up 3 DS1 line 3 0 = loop down 1 = loop up ... ... 28 DS1 line 28 0 = loop down 1 = loop up 29 all DS1 lines 0 = loop up 1 = loop down ")


class _Cds3FarEndLineLoopbackStatus_Type(Unsigned32):
    """Custom type cds3FarEndLineLoopbackStatus based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3FarEndLineLoopbackStatus_Type.__name__ = "Unsigned32"
_Cds3FarEndLineLoopbackStatus_Object = MibTableColumn
cds3FarEndLineLoopbackStatus = _Cds3FarEndLineLoopbackStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 1, 1, 1, 10),
    _Cds3FarEndLineLoopbackStatus_Type()
)
cds3FarEndLineLoopbackStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3FarEndLineLoopbackStatus.setStatus("current")
if mibBuilder.loadTexts:
    cds3FarEndLineLoopbackStatus.setDescription("Indicates the loopback status of the far end DS3,DS1 when remote DS1 loopback request is initiated. The remote DS1 loopback is initiated by setting dsx3SendCode object to dsx3SendDS1LoopCode(5). For unchannelized DS3 applications DS1s are unassigned. Following table lists the mapping of Bit position to DS1 or DS3 lines and the value. Bit Position Line number value ---------------------------------------- 0 DS3 Line 0 = line loopback activate 1 = line loopback deactivate 1 DS1 line 1 0 = loop down 1 = loop up 2 DS1 line 2 0 = loop down 1 = loop up 3 DS1 line 3 0 = loop down 1 = loop up ... ... 28 DS1 line 29 0 = loop down 1 = loop up 29 all DS1 lines 0 = loop down 1 = loop up ")
_Cds3Alarm_ObjectIdentity = ObjectIdentity
cds3Alarm = _Cds3Alarm_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2)
)
_Cds3AlarmConfig_ObjectIdentity = ObjectIdentity
cds3AlarmConfig = _Cds3AlarmConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1)
)
_Cds3AlarmConfigTable_Object = MibTable
cds3AlarmConfigTable = _Cds3AlarmConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 1)
)
if mibBuilder.loadTexts:
    cds3AlarmConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cds3AlarmConfigTable.setDescription("The DS3 interface alarm configuration table. This table contains the parameters associated with detecting and declaring alarms for the interface. The parameters include severity of alarm, alarm integration parameters and 15 minute and 24 hour thresholds.")
_Cds3AlarmConfigEntry_Object = MibTableRow
cds3AlarmConfigEntry = _Cds3AlarmConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 1, 1)
)
cds3AlarmConfigEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cds3AlarmConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cds3AlarmConfigEntry.setDescription("An entry in the T3/E3 Alarm Configuration Table. The entries are automatically created for an ifType value of 'ds3'(30), with default values for objects. Thresholds may be configured for: Line Code Violations(LCV), LineErrored Seconds(LES), Line Severely Errored Seconds(LSES), P-bit Coding Violations(PCV), P-bit Errored Seconds(PES), P-bit Severely Errored Seconds(PSES), Severely Errored Seconds(SES), Severely Errored Framing Seconds(SEFS), Unavailable Seconds(UAS), C-bit coding violations(CCV), C-bit errored seconds(CES), C-bit errored seconds(CSES). Once these thresholds are exceeded, minor or major alarms are raised. Please refer to RFC2496 for descriptions of these errors.")


class _Cds3NEAlarmUpCount_Type(Unsigned32):
    """Custom type cds3NEAlarmUpCount based on Unsigned32"""
    defaultValue = 6

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3NEAlarmUpCount_Type.__name__ = "Unsigned32"
_Cds3NEAlarmUpCount_Object = MibTableColumn
cds3NEAlarmUpCount = _Cds3NEAlarmUpCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 1, 1, 1),
    _Cds3NEAlarmUpCount_Type()
)
cds3NEAlarmUpCount.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3NEAlarmUpCount.setStatus("current")
if mibBuilder.loadTexts:
    cds3NEAlarmUpCount.setDescription("This parameter specifies the increment to the Near End alarm integration counters. The local alarms are LOS and LOF. The Default value is 6 and the integration counter is incremented by this value every 10 ms while the alarm persists. The counter is decremented by the value of 'cds3NEAlarmDownCount' while there is no alarm (the counter does not decrement below zero). When the integration counter exceeds 'cds3NEAlarmThreshold' an Alarm of the severity specified for the particular Near End alarm is declared.")


class _Cds3NEAlarmDownCount_Type(Unsigned32):
    """Custom type cds3NEAlarmDownCount based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3NEAlarmDownCount_Type.__name__ = "Unsigned32"
_Cds3NEAlarmDownCount_Object = MibTableColumn
cds3NEAlarmDownCount = _Cds3NEAlarmDownCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 1, 1, 2),
    _Cds3NEAlarmDownCount_Type()
)
cds3NEAlarmDownCount.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3NEAlarmDownCount.setStatus("current")
if mibBuilder.loadTexts:
    cds3NEAlarmDownCount.setDescription("This parameter specifies the decrement to the Near End alarm integration counters. The alarms are LOS and LOF. The Default value is 1 and the integration counter is decremented by this value every 10 ms while no alarm persists. The counter is incremented by the value of cds3NEAlarmUpCount while there is no alarm (the counter does not decrement below zero). When the integration counter reaches zero any Alarm previously declared is removed.")


class _Cds3NEAlarmThreshold_Type(Unsigned32):
    """Custom type cds3NEAlarmThreshold based on Unsigned32"""
    defaultValue = 150

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3NEAlarmThreshold_Type.__name__ = "Unsigned32"
_Cds3NEAlarmThreshold_Object = MibTableColumn
cds3NEAlarmThreshold = _Cds3NEAlarmThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 1, 1, 3),
    _Cds3NEAlarmThreshold_Type()
)
cds3NEAlarmThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3NEAlarmThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cds3NEAlarmThreshold.setDescription("The value set in this object determines the value that the alarm integration counter must reach for an near end alarm to be declared. If the up count is 6, and the threshold 150, an Alarm is integrated in 2.5 seconds. If the down count is 1, then alarm will be cleared in 15 seconds.")


class _Cds3FEAlarmUpCount_Type(Unsigned32):
    """Custom type cds3FEAlarmUpCount based on Unsigned32"""
    defaultValue = 6

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3FEAlarmUpCount_Type.__name__ = "Unsigned32"
_Cds3FEAlarmUpCount_Object = MibTableColumn
cds3FEAlarmUpCount = _Cds3FEAlarmUpCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 1, 1, 4),
    _Cds3FEAlarmUpCount_Type()
)
cds3FEAlarmUpCount.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3FEAlarmUpCount.setStatus("current")
if mibBuilder.loadTexts:
    cds3FEAlarmUpCount.setDescription("This parameter specifies the increment to the Far End alarm integration counters. The alarms are Remote Alarm Indication (RAI) and Alarm Indication Signal(AIS). The integration counter is incremented by this value every 10 ms while the alarm persists. The counter is decremented by this value while there is no alarm (the counter does not decrement below zero). When the integration counter exceeds cds3FEAlarmThreshold an Alarm of the severity specified for the particular far end alarm is declared.")


class _Cds3FEAlarmDownCount_Type(Unsigned32):
    """Custom type cds3FEAlarmDownCount based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3FEAlarmDownCount_Type.__name__ = "Unsigned32"
_Cds3FEAlarmDownCount_Object = MibTableColumn
cds3FEAlarmDownCount = _Cds3FEAlarmDownCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 1, 1, 5),
    _Cds3FEAlarmDownCount_Type()
)
cds3FEAlarmDownCount.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3FEAlarmDownCount.setStatus("current")
if mibBuilder.loadTexts:
    cds3FEAlarmDownCount.setDescription("This parameter specifies the decrement to the Far End alarm integration counters. The alarms are Alarm Indication Signal (AIS) and Remote Alarm Indication (RAI). The integration counter is decremented by this value every 10 ms (till zero), while no alarm persists. The counter is incremented by this value while there is no alarm. When the integration counter decrements to zero any previously declared Alarm is removed.")


class _Cds3FEAlarmThreshold_Type(Unsigned32):
    """Custom type cds3FEAlarmThreshold based on Unsigned32"""
    defaultValue = 150

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3FEAlarmThreshold_Type.__name__ = "Unsigned32"
_Cds3FEAlarmThreshold_Object = MibTableColumn
cds3FEAlarmThreshold = _Cds3FEAlarmThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 1, 1, 6),
    _Cds3FEAlarmThreshold_Type()
)
cds3FEAlarmThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3FEAlarmThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cds3FEAlarmThreshold.setDescription("The value set in this object determines the value that the alarm integration counter must reach for an far end Alarm to be declared. If the up count is 6, the down count is 1 and the threshold 150, an Alarm is integrated in 2.5 sec and removed in 15 seconds.")


class _Cds3StatisticalAlarmSeverity_Type(Integer32):
    """Custom type cds3StatisticalAlarmSeverity based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("minor", 1),
          ("major", 2),
          ("none", 3))
    )


_Cds3StatisticalAlarmSeverity_Type.__name__ = "Integer32"
_Cds3StatisticalAlarmSeverity_Object = MibTableColumn
cds3StatisticalAlarmSeverity = _Cds3StatisticalAlarmSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 1, 1, 7),
    _Cds3StatisticalAlarmSeverity_Type()
)
cds3StatisticalAlarmSeverity.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3StatisticalAlarmSeverity.setStatus("current")
if mibBuilder.loadTexts:
    cds3StatisticalAlarmSeverity.setDescription("This variable is used to setup the severity of any of the Statistical alarms. So when a Statistical Counter exceeds its specified threshold the system will send the alarm with appropriate severity. A value of none(3) indicates that no alarm will be raised.")


class _Cds3LCV15MinThreshold_Type(Unsigned32):
    """Custom type cds3LCV15MinThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3LCV15MinThreshold_Type.__name__ = "Unsigned32"
_Cds3LCV15MinThreshold_Object = MibTableColumn
cds3LCV15MinThreshold = _Cds3LCV15MinThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 1, 1, 8),
    _Cds3LCV15MinThreshold_Type()
)
cds3LCV15MinThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3LCV15MinThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cds3LCV15MinThreshold.setReference("RFC2496")
if mibBuilder.loadTexts:
    cds3LCV15MinThreshold.setDescription("The value set in this object determines the value which when exceeded in a 15 minute window causes a statistical alarm to be declared.")


class _Cds3LCV24HrThreshold_Type(Unsigned32):
    """Custom type cds3LCV24HrThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3LCV24HrThreshold_Type.__name__ = "Unsigned32"
_Cds3LCV24HrThreshold_Object = MibTableColumn
cds3LCV24HrThreshold = _Cds3LCV24HrThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 1, 1, 9),
    _Cds3LCV24HrThreshold_Type()
)
cds3LCV24HrThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3LCV24HrThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cds3LCV24HrThreshold.setReference("RFC2496")
if mibBuilder.loadTexts:
    cds3LCV24HrThreshold.setDescription("The value set in this object determines the value which when exceeded in a sliding 24 hour window causes a statistical alarm to be declared. The threshold is checked every 15 minutes for the preceding 24 hour interval.")


class _Cds3LES15MinThreshold_Type(Unsigned32):
    """Custom type cds3LES15MinThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3LES15MinThreshold_Type.__name__ = "Unsigned32"
_Cds3LES15MinThreshold_Object = MibTableColumn
cds3LES15MinThreshold = _Cds3LES15MinThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 1, 1, 10),
    _Cds3LES15MinThreshold_Type()
)
cds3LES15MinThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3LES15MinThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cds3LES15MinThreshold.setReference("RFC2496")
if mibBuilder.loadTexts:
    cds3LES15MinThreshold.setDescription("The value set in this object determines the value which when exceeded in a 15 minute window causes which when exceeded in a 15 minute window causes a statistical alarm to be declared.")


class _Cds3LES24HrThreshold_Type(Unsigned32):
    """Custom type cds3LES24HrThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3LES24HrThreshold_Type.__name__ = "Unsigned32"
_Cds3LES24HrThreshold_Object = MibTableColumn
cds3LES24HrThreshold = _Cds3LES24HrThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 1, 1, 11),
    _Cds3LES24HrThreshold_Type()
)
cds3LES24HrThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3LES24HrThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cds3LES24HrThreshold.setReference("RFC2496")
if mibBuilder.loadTexts:
    cds3LES24HrThreshold.setDescription("The value set in this object determines the value which when exceeded in a sliding 24 hour window causes a statistical alarm to be declared. The threshold is checked every 15 minutes for the preceding 24 hour interval.")


class _Cds3PCV15MinThreshold_Type(Unsigned32):
    """Custom type cds3PCV15MinThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3PCV15MinThreshold_Type.__name__ = "Unsigned32"
_Cds3PCV15MinThreshold_Object = MibTableColumn
cds3PCV15MinThreshold = _Cds3PCV15MinThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 1, 1, 12),
    _Cds3PCV15MinThreshold_Type()
)
cds3PCV15MinThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3PCV15MinThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cds3PCV15MinThreshold.setReference("RFC2496")
if mibBuilder.loadTexts:
    cds3PCV15MinThreshold.setDescription("The value set in this object determines the value which when exceeded in a 15 minute window causes a statistical alarm to be declared. Not for E3.")


class _Cds3PCV24HrThreshold_Type(Unsigned32):
    """Custom type cds3PCV24HrThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3PCV24HrThreshold_Type.__name__ = "Unsigned32"
_Cds3PCV24HrThreshold_Object = MibTableColumn
cds3PCV24HrThreshold = _Cds3PCV24HrThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 1, 1, 13),
    _Cds3PCV24HrThreshold_Type()
)
cds3PCV24HrThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3PCV24HrThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cds3PCV24HrThreshold.setReference("RFC2496")
if mibBuilder.loadTexts:
    cds3PCV24HrThreshold.setDescription("The value set in this object determines the value which when exceeded in a sliding 24 hour window causes a statistical alarm to be declared. The threshold is checked every 15 minutes for the preceding 24 hour interval. Not for E3.")


class _Cds3PES15MinThreshold_Type(Unsigned32):
    """Custom type cds3PES15MinThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3PES15MinThreshold_Type.__name__ = "Unsigned32"
_Cds3PES15MinThreshold_Object = MibTableColumn
cds3PES15MinThreshold = _Cds3PES15MinThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 1, 1, 14),
    _Cds3PES15MinThreshold_Type()
)
cds3PES15MinThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3PES15MinThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cds3PES15MinThreshold.setReference("RFC2496")
if mibBuilder.loadTexts:
    cds3PES15MinThreshold.setDescription("The value set in this object determines the value which when exceeded in a 15 minute window causes a statistical alarm to be declared. Not for E3.")


class _Cds3PES24HrThreshold_Type(Unsigned32):
    """Custom type cds3PES24HrThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3PES24HrThreshold_Type.__name__ = "Unsigned32"
_Cds3PES24HrThreshold_Object = MibTableColumn
cds3PES24HrThreshold = _Cds3PES24HrThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 1, 1, 15),
    _Cds3PES24HrThreshold_Type()
)
cds3PES24HrThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3PES24HrThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cds3PES24HrThreshold.setReference("RFC2496")
if mibBuilder.loadTexts:
    cds3PES24HrThreshold.setDescription("The value set in this object determines the value which when exceeded in a sliding 24 hour window causes a statistical alarm to be declared. The threshold is checked every 15 minutes for the preceding 24 hour interval. Not for E3.")


class _Cds3PSES15MinThreshold_Type(Unsigned32):
    """Custom type cds3PSES15MinThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3PSES15MinThreshold_Type.__name__ = "Unsigned32"
_Cds3PSES15MinThreshold_Object = MibTableColumn
cds3PSES15MinThreshold = _Cds3PSES15MinThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 1, 1, 16),
    _Cds3PSES15MinThreshold_Type()
)
cds3PSES15MinThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3PSES15MinThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cds3PSES15MinThreshold.setReference("RFC2496")
if mibBuilder.loadTexts:
    cds3PSES15MinThreshold.setDescription("The value set in this object determines the value which when exceeded in a 15 minute window causes a statistical alarm to be declared. Not for E3.")


class _Cds3PSES24HrThreshold_Type(Unsigned32):
    """Custom type cds3PSES24HrThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3PSES24HrThreshold_Type.__name__ = "Unsigned32"
_Cds3PSES24HrThreshold_Object = MibTableColumn
cds3PSES24HrThreshold = _Cds3PSES24HrThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 1, 1, 17),
    _Cds3PSES24HrThreshold_Type()
)
cds3PSES24HrThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3PSES24HrThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cds3PSES24HrThreshold.setReference("RFC2496")
if mibBuilder.loadTexts:
    cds3PSES24HrThreshold.setDescription("The value set in this object determines the value which when exceeded in a sliding 24 hour window causes a statistical alarm to be declared. The threshold is checked every 15 minutes for the preceding 24 hour interval. Not for E3.")


class _Cds3SEFS15MinThreshold_Type(Unsigned32):
    """Custom type cds3SEFS15MinThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3SEFS15MinThreshold_Type.__name__ = "Unsigned32"
_Cds3SEFS15MinThreshold_Object = MibTableColumn
cds3SEFS15MinThreshold = _Cds3SEFS15MinThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 1, 1, 18),
    _Cds3SEFS15MinThreshold_Type()
)
cds3SEFS15MinThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3SEFS15MinThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cds3SEFS15MinThreshold.setReference("RFC2496")
if mibBuilder.loadTexts:
    cds3SEFS15MinThreshold.setDescription("The value set in this object determines the value which when exceeded in a 15 minute window causes a statistical alarm to be declared.")


class _Cds3SEFS24HrThreshold_Type(Unsigned32):
    """Custom type cds3SEFS24HrThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3SEFS24HrThreshold_Type.__name__ = "Unsigned32"
_Cds3SEFS24HrThreshold_Object = MibTableColumn
cds3SEFS24HrThreshold = _Cds3SEFS24HrThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 1, 1, 19),
    _Cds3SEFS24HrThreshold_Type()
)
cds3SEFS24HrThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3SEFS24HrThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cds3SEFS24HrThreshold.setReference("RFC2496")
if mibBuilder.loadTexts:
    cds3SEFS24HrThreshold.setDescription("The value set in this object determines the value which when exceeded in a sliding 24 hour window causes a statistical alarm to be declared. The threshold is checked every 15 minutes for the preceding 24 hour interval")


class _Cds3UAS15MinThreshold_Type(Unsigned32):
    """Custom type cds3UAS15MinThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3UAS15MinThreshold_Type.__name__ = "Unsigned32"
_Cds3UAS15MinThreshold_Object = MibTableColumn
cds3UAS15MinThreshold = _Cds3UAS15MinThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 1, 1, 20),
    _Cds3UAS15MinThreshold_Type()
)
cds3UAS15MinThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3UAS15MinThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cds3UAS15MinThreshold.setReference("RFC2496")
if mibBuilder.loadTexts:
    cds3UAS15MinThreshold.setDescription("The value set in this object determines the value which when exceeded in a 15 minute window causes a statistical alarm to be declared.")


class _Cds3UAS24HrThreshold_Type(Unsigned32):
    """Custom type cds3UAS24HrThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3UAS24HrThreshold_Type.__name__ = "Unsigned32"
_Cds3UAS24HrThreshold_Object = MibTableColumn
cds3UAS24HrThreshold = _Cds3UAS24HrThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 1, 1, 21),
    _Cds3UAS24HrThreshold_Type()
)
cds3UAS24HrThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3UAS24HrThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cds3UAS24HrThreshold.setReference("RFC2496")
if mibBuilder.loadTexts:
    cds3UAS24HrThreshold.setDescription("The value set in this object determines the value which when exceeded in a sliding 24 hour window causes a statistical alarm to be declared. The threshold is checked every 15 minutes for the preceding 24 hour interval")


class _Cds3CCV15MinThreshold_Type(Unsigned32):
    """Custom type cds3CCV15MinThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3CCV15MinThreshold_Type.__name__ = "Unsigned32"
_Cds3CCV15MinThreshold_Object = MibTableColumn
cds3CCV15MinThreshold = _Cds3CCV15MinThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 1, 1, 22),
    _Cds3CCV15MinThreshold_Type()
)
cds3CCV15MinThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3CCV15MinThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cds3CCV15MinThreshold.setReference("RFC2496")
if mibBuilder.loadTexts:
    cds3CCV15MinThreshold.setDescription("The value set in this object determines the value which when exceeded in a 15 minute window causes a statistical alarm to be declared. Not for E3.")


class _Cds3CCV24HrThreshold_Type(Unsigned32):
    """Custom type cds3CCV24HrThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3CCV24HrThreshold_Type.__name__ = "Unsigned32"
_Cds3CCV24HrThreshold_Object = MibTableColumn
cds3CCV24HrThreshold = _Cds3CCV24HrThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 1, 1, 23),
    _Cds3CCV24HrThreshold_Type()
)
cds3CCV24HrThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3CCV24HrThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cds3CCV24HrThreshold.setReference("RFC2496")
if mibBuilder.loadTexts:
    cds3CCV24HrThreshold.setDescription("The value set in this object determines the value which when exceeded in a sliding 24 hour window causes a statistical alarm to be declared. The threshold is checked every 15 minutes for the preceding 24 hour interval. Not for E3.")


class _Cds3CES15MinThreshold_Type(Unsigned32):
    """Custom type cds3CES15MinThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3CES15MinThreshold_Type.__name__ = "Unsigned32"
_Cds3CES15MinThreshold_Object = MibTableColumn
cds3CES15MinThreshold = _Cds3CES15MinThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 1, 1, 24),
    _Cds3CES15MinThreshold_Type()
)
cds3CES15MinThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3CES15MinThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cds3CES15MinThreshold.setReference("RFC2496")
if mibBuilder.loadTexts:
    cds3CES15MinThreshold.setDescription("The value set in this object determines the value which when exceeded in a 15 minute window causes a statistical alarm to be declared. Not for E3.")


class _Cds3CES24HrThreshold_Type(Unsigned32):
    """Custom type cds3CES24HrThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3CES24HrThreshold_Type.__name__ = "Unsigned32"
_Cds3CES24HrThreshold_Object = MibTableColumn
cds3CES24HrThreshold = _Cds3CES24HrThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 1, 1, 25),
    _Cds3CES24HrThreshold_Type()
)
cds3CES24HrThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3CES24HrThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cds3CES24HrThreshold.setReference("RFC2496")
if mibBuilder.loadTexts:
    cds3CES24HrThreshold.setDescription("The value set in this object determines the value which when exceeded in a sliding 24 hour window causes a statistical alarm to be declared. Not for E3.")


class _Cds3CSES15MinThreshold_Type(Unsigned32):
    """Custom type cds3CSES15MinThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3CSES15MinThreshold_Type.__name__ = "Unsigned32"
_Cds3CSES15MinThreshold_Object = MibTableColumn
cds3CSES15MinThreshold = _Cds3CSES15MinThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 1, 1, 26),
    _Cds3CSES15MinThreshold_Type()
)
cds3CSES15MinThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3CSES15MinThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cds3CSES15MinThreshold.setReference("RFC2496")
if mibBuilder.loadTexts:
    cds3CSES15MinThreshold.setDescription("The value set in this object determines the value which when exceeded in a 15 minute window causes a statistical alarm to be declared. Not for E3.")


class _Cds3CSES24HrThreshold_Type(Unsigned32):
    """Custom type cds3CSES24HrThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3CSES24HrThreshold_Type.__name__ = "Unsigned32"
_Cds3CSES24HrThreshold_Object = MibTableColumn
cds3CSES24HrThreshold = _Cds3CSES24HrThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 1, 1, 27),
    _Cds3CSES24HrThreshold_Type()
)
cds3CSES24HrThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3CSES24HrThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cds3CSES24HrThreshold.setReference("RFC2496")
if mibBuilder.loadTexts:
    cds3CSES24HrThreshold.setDescription("The value set in this object determines the value which when exceeded in a sliding 24 hour window causes a statistical alarm to be declared. Not for E3.")


class _Cds3LSES15MinThreshold_Type(Unsigned32):
    """Custom type cds3LSES15MinThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3LSES15MinThreshold_Type.__name__ = "Unsigned32"
_Cds3LSES15MinThreshold_Object = MibTableColumn
cds3LSES15MinThreshold = _Cds3LSES15MinThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 1, 1, 28),
    _Cds3LSES15MinThreshold_Type()
)
cds3LSES15MinThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3LSES15MinThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cds3LSES15MinThreshold.setReference("Bellcore TR-TSV-000773")
if mibBuilder.loadTexts:
    cds3LSES15MinThreshold.setDescription("Used to set the 15 minute threshold for LSES(Line Severely Errored Seconds). The value set in this object determines the value which when exceeded in a 15 minute window causes a statistical alarm to be declared.")


class _Cds3LSES24HrThreshold_Type(Unsigned32):
    """Custom type cds3LSES24HrThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3LSES24HrThreshold_Type.__name__ = "Unsigned32"
_Cds3LSES24HrThreshold_Object = MibTableColumn
cds3LSES24HrThreshold = _Cds3LSES24HrThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 1, 1, 29),
    _Cds3LSES24HrThreshold_Type()
)
cds3LSES24HrThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3LSES24HrThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cds3LSES24HrThreshold.setReference("Bellcore TR-TSV-000773")
if mibBuilder.loadTexts:
    cds3LSES24HrThreshold.setDescription("The value set in this object determines the value which when exceeded in a sliding 24 hour window causes a statistical alarm to be declared.")


class _Cds3LineStatisticalAlarmState_Type(Unsigned32):
    """Custom type cds3LineStatisticalAlarmState based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3LineStatisticalAlarmState_Type.__name__ = "Unsigned32"
_Cds3LineStatisticalAlarmState_Object = MibTableColumn
cds3LineStatisticalAlarmState = _Cds3LineStatisticalAlarmState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 1, 1, 30),
    _Cds3LineStatisticalAlarmState_Type()
)
cds3LineStatisticalAlarmState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3LineStatisticalAlarmState.setStatus("current")
if mibBuilder.loadTexts:
    cds3LineStatisticalAlarmState.setDescription("This is a bitmap of the DS3 Line Statistical alarms. It is represented as a sum where value 2^(N-1) is added to the sum if threshold corresponding to bit N is exceeded. Zero indicates no alarms. Itemized below are the individual alarm bits: BitPosition Alarm ----------- ----- 1 PES current 15 minute threshold exceeded 2 PES 24 hour threshold exceeded 3 PSES current 15 minute threshold exceeded 4 PSES 24 hour threshold exceeded 5 SEFS current 15 minute threshold exceeded 6 SEFS 24 hour threshold exceeded 7 UAS current 15 minute threshold exceeded 8 UAS 24 hour threshold exceeded 9 LCV current 15 minute threshold exceeded 10 LCV 24 hour threshold exceeded 11 PCV current 15 minute threshold exceeded 12 PCV 24 hour threshold exceeded 13 LES current 15 minute threshold exceeded 14 LES 24 hour threshold exceeded 15 CCV current 15 minute threshold exceeded 16 CCV 24 hour threshold exceeded 17 CES current 15 minute threshold exceeded 18 CES 24 hour threshold exceeded 19 CSES current 15 minute threshold exceeded 20 CSES 24 hour threshold exceeded 21 LSES current 15 minute threshold exceeded 22 LSES 24 hour threshold exceeded")
_Cds3AlarmConfigPlcpTable_Object = MibTable
cds3AlarmConfigPlcpTable = _Cds3AlarmConfigPlcpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 2)
)
if mibBuilder.loadTexts:
    cds3AlarmConfigPlcpTable.setStatus("current")
if mibBuilder.loadTexts:
    cds3AlarmConfigPlcpTable.setDescription("The ATM interface PLCP alarm configuration table. PLCP is a sublayer over the DS3 interface, that carries ATM cells.")
_Cds3AlarmConfigPlcpEntry_Object = MibTableRow
cds3AlarmConfigPlcpEntry = _Cds3AlarmConfigPlcpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 2, 1)
)
cds3AlarmConfigPlcpEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cds3AlarmConfigPlcpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cds3AlarmConfigPlcpEntry.setDescription("An entry in the DS3 PLCP Alarm Configuration table. The entries contain parameters to configure DS3 PLCP error statistics thresholds, so that an alarm is raised whenever any threshold is exceeded. The entries are automatically created for active DS3 interfaces with Plcp framing enabled, with default values for objects.")


class _Cds3PlcpStatisticalAlarmSeverity_Type(Integer32):
    """Custom type cds3PlcpStatisticalAlarmSeverity based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("minor", 1),
          ("major", 2),
          ("none", 3))
    )


_Cds3PlcpStatisticalAlarmSeverity_Type.__name__ = "Integer32"
_Cds3PlcpStatisticalAlarmSeverity_Object = MibTableColumn
cds3PlcpStatisticalAlarmSeverity = _Cds3PlcpStatisticalAlarmSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 2, 1, 1),
    _Cds3PlcpStatisticalAlarmSeverity_Type()
)
cds3PlcpStatisticalAlarmSeverity.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3PlcpStatisticalAlarmSeverity.setStatus("current")
if mibBuilder.loadTexts:
    cds3PlcpStatisticalAlarmSeverity.setDescription("This variable sets up the severity of PLCP Statistical alarm. So when PLCP Statistical alarm is detected the module will send the alarm with appropriate severity. A value of none(3) indicates that no alarm will be raised.")


class _Cds3PlcpBip8CV15MinThreshold_Type(Unsigned32):
    """Custom type cds3PlcpBip8CV15MinThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3PlcpBip8CV15MinThreshold_Type.__name__ = "Unsigned32"
_Cds3PlcpBip8CV15MinThreshold_Object = MibTableColumn
cds3PlcpBip8CV15MinThreshold = _Cds3PlcpBip8CV15MinThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 2, 1, 2),
    _Cds3PlcpBip8CV15MinThreshold_Type()
)
cds3PlcpBip8CV15MinThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3PlcpBip8CV15MinThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cds3PlcpBip8CV15MinThreshold.setDescription("The value set in this object determines the value which when exceeded in a 15 minute window causes a statistical alarm to be declared.")


class _Cds3PlcpBip8CV24HrThreshold_Type(Unsigned32):
    """Custom type cds3PlcpBip8CV24HrThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3PlcpBip8CV24HrThreshold_Type.__name__ = "Unsigned32"
_Cds3PlcpBip8CV24HrThreshold_Object = MibTableColumn
cds3PlcpBip8CV24HrThreshold = _Cds3PlcpBip8CV24HrThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 2, 1, 3),
    _Cds3PlcpBip8CV24HrThreshold_Type()
)
cds3PlcpBip8CV24HrThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3PlcpBip8CV24HrThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cds3PlcpBip8CV24HrThreshold.setDescription("The value set in this object determines the value which when exceeded in a sliding 24 hour window causes a statistical alarm to be declared. The threshold is checked every 15 minutes for the preceding 24 hour interval.")


class _Cds3PlcpBip8ES15MinThreshold_Type(Unsigned32):
    """Custom type cds3PlcpBip8ES15MinThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3PlcpBip8ES15MinThreshold_Type.__name__ = "Unsigned32"
_Cds3PlcpBip8ES15MinThreshold_Object = MibTableColumn
cds3PlcpBip8ES15MinThreshold = _Cds3PlcpBip8ES15MinThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 2, 1, 4),
    _Cds3PlcpBip8ES15MinThreshold_Type()
)
cds3PlcpBip8ES15MinThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3PlcpBip8ES15MinThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cds3PlcpBip8ES15MinThreshold.setDescription("The value set in this object determines the value which when exceeded in a 15 minute window causes a statistical alarm to be declared.")


class _Cds3PlcpBip8ES24HrThreshold_Type(Unsigned32):
    """Custom type cds3PlcpBip8ES24HrThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3PlcpBip8ES24HrThreshold_Type.__name__ = "Unsigned32"
_Cds3PlcpBip8ES24HrThreshold_Object = MibTableColumn
cds3PlcpBip8ES24HrThreshold = _Cds3PlcpBip8ES24HrThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 2, 1, 5),
    _Cds3PlcpBip8ES24HrThreshold_Type()
)
cds3PlcpBip8ES24HrThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3PlcpBip8ES24HrThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cds3PlcpBip8ES24HrThreshold.setDescription("The value set in this object determines the value which when exceeded in a sliding 24 hour window causes a statistical alarm to be declared. The threshold is checked every 15 minutes for the preceding 24 hour interval.")


class _Cds3PlcpBip8SES15MinThreshold_Type(Unsigned32):
    """Custom type cds3PlcpBip8SES15MinThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3PlcpBip8SES15MinThreshold_Type.__name__ = "Unsigned32"
_Cds3PlcpBip8SES15MinThreshold_Object = MibTableColumn
cds3PlcpBip8SES15MinThreshold = _Cds3PlcpBip8SES15MinThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 2, 1, 6),
    _Cds3PlcpBip8SES15MinThreshold_Type()
)
cds3PlcpBip8SES15MinThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3PlcpBip8SES15MinThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cds3PlcpBip8SES15MinThreshold.setDescription("The value set in this object determines the value which when exceeded in a 15 minute window causes a statistical alarm to be declared.")


class _Cds3PlcpBip8SES24HrThreshold_Type(Unsigned32):
    """Custom type cds3PlcpBip8SES24HrThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3PlcpBip8SES24HrThreshold_Type.__name__ = "Unsigned32"
_Cds3PlcpBip8SES24HrThreshold_Object = MibTableColumn
cds3PlcpBip8SES24HrThreshold = _Cds3PlcpBip8SES24HrThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 2, 1, 7),
    _Cds3PlcpBip8SES24HrThreshold_Type()
)
cds3PlcpBip8SES24HrThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3PlcpBip8SES24HrThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cds3PlcpBip8SES24HrThreshold.setDescription("The value set in this object determines the value which when exceeded in a sliding 24 hour window causes a statistical alarm to be declared. The threshold is checked every 15 minutes for the preceding 24 hour interval.")


class _Cds3PlcpSEFS15MinThreshold_Type(Unsigned32):
    """Custom type cds3PlcpSEFS15MinThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3PlcpSEFS15MinThreshold_Type.__name__ = "Unsigned32"
_Cds3PlcpSEFS15MinThreshold_Object = MibTableColumn
cds3PlcpSEFS15MinThreshold = _Cds3PlcpSEFS15MinThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 2, 1, 8),
    _Cds3PlcpSEFS15MinThreshold_Type()
)
cds3PlcpSEFS15MinThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3PlcpSEFS15MinThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cds3PlcpSEFS15MinThreshold.setDescription("The value set in this object determines the value which when exceeded in a 15 minute window causes a statistical alarm to be declared.")


class _Cds3PlcpSEFS24HrThreshold_Type(Unsigned32):
    """Custom type cds3PlcpSEFS24HrThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3PlcpSEFS24HrThreshold_Type.__name__ = "Unsigned32"
_Cds3PlcpSEFS24HrThreshold_Object = MibTableColumn
cds3PlcpSEFS24HrThreshold = _Cds3PlcpSEFS24HrThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 2, 1, 9),
    _Cds3PlcpSEFS24HrThreshold_Type()
)
cds3PlcpSEFS24HrThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3PlcpSEFS24HrThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cds3PlcpSEFS24HrThreshold.setDescription("The value set in this object determines the value which when exceeded in a sliding 24 hour window causes a statistical alarm to be declared. The threshold is checked every 15 minutes for the preceding 24 hour interval.")


class _Cds3PlcpUAS15MinThreshold_Type(Unsigned32):
    """Custom type cds3PlcpUAS15MinThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3PlcpUAS15MinThreshold_Type.__name__ = "Unsigned32"
_Cds3PlcpUAS15MinThreshold_Object = MibTableColumn
cds3PlcpUAS15MinThreshold = _Cds3PlcpUAS15MinThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 2, 1, 10),
    _Cds3PlcpUAS15MinThreshold_Type()
)
cds3PlcpUAS15MinThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3PlcpUAS15MinThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cds3PlcpUAS15MinThreshold.setDescription("The value set in this object determines the value which when exceeded in a 15 minute window causes a statistical alarm to be declared.")


class _Cds3PlcpUAS24HrThreshold_Type(Unsigned32):
    """Custom type cds3PlcpUAS24HrThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Cds3PlcpUAS24HrThreshold_Type.__name__ = "Unsigned32"
_Cds3PlcpUAS24HrThreshold_Object = MibTableColumn
cds3PlcpUAS24HrThreshold = _Cds3PlcpUAS24HrThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 1, 2, 1, 11),
    _Cds3PlcpUAS24HrThreshold_Type()
)
cds3PlcpUAS24HrThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cds3PlcpUAS24HrThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cds3PlcpUAS24HrThreshold.setDescription("The value set in this object determines the value which when exceeded in a sliding 24 hour window causes a statistical alarm to be declared. The threshold is checked every 15 minutes for the preceding 24 hour interval.")
_Cds3AlarmPlcpTable_Object = MibTable
cds3AlarmPlcpTable = _Cds3AlarmPlcpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cds3AlarmPlcpTable.setStatus("current")
if mibBuilder.loadTexts:
    cds3AlarmPlcpTable.setDescription("The Plcp interface alarm table. This table maintains the CV,ES,SES, SEFS and UAS for DS3 line with Plcp framing selected. Please refer to RFC2496 for description of these various error statistics.")
_Cds3AlarmPlcpEntry_Object = MibTableRow
cds3AlarmPlcpEntry = _Cds3AlarmPlcpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 2, 1)
)
cds3AlarmPlcpEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cds3AlarmPlcpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cds3AlarmPlcpEntry.setDescription("An entry in the DS3 Plcp Alarm table. Bucket statistics(15 minute and 24 hour interval statistics) are gathered for each existing DS3 line with PLCP frame format selected. An entry is created automatically and is indexed by the DS3 line number. ")
_Cds3PlcpLineAlarmState_Type = Unsigned32
_Cds3PlcpLineAlarmState_Object = MibTableColumn
cds3PlcpLineAlarmState = _Cds3PlcpLineAlarmState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 2, 1, 1),
    _Cds3PlcpLineAlarmState_Type()
)
cds3PlcpLineAlarmState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3PlcpLineAlarmState.setStatus("current")
if mibBuilder.loadTexts:
    cds3PlcpLineAlarmState.setDescription("This variable is a bitmap of the DS3 Line ALarms. It is represented as sum where value 2^(N-1) is added to the sum if alarm corresponding to bit N is exceeded. A value of zero for this object indicates no alarms. Itemized below are the individual bits: BitPosition Alarm ----------- ----- 1 Receiving RAI 2 Transmitting RAI 3 Receiving OOF 4 Near End Local Loopback in effect 5 Near End Remote Loopback in effect ")
_Cds3PlcpLineStatisticalAlarmState_Type = Unsigned32
_Cds3PlcpLineStatisticalAlarmState_Object = MibTableColumn
cds3PlcpLineStatisticalAlarmState = _Cds3PlcpLineStatisticalAlarmState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 2, 1, 2),
    _Cds3PlcpLineStatisticalAlarmState_Type()
)
cds3PlcpLineStatisticalAlarmState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3PlcpLineStatisticalAlarmState.setStatus("current")
if mibBuilder.loadTexts:
    cds3PlcpLineStatisticalAlarmState.setDescription("This variable is a bitmap of the DS3 Plcp Line Statictical Alarms. It is represented as a sum, where value 2^(N-1) is added to the sum if threshold corresponding to bit N is exceeded. A value of zero for this object indicates no alarms. Itemized below are the individual alarm bits: BitPosition Alarm ----------- ----- 1 Bip8CV 15 minute threshold exceeded 2 Bip8CV 24 hour threshold exceeded 3 Bip8ES 15 minute threshold exceeded 4 Bip8ES 24 hour threshold exceeded 5 Bip8SES 15 minute threshold exceeded 6 Bip8SES 24 hour threshold exceeded 7 Plcp SEFS 15 minute threshold exceeded 8 Plcp SEFS 24 hour threshold exceeded 9 Plcp UAS 15 minute threshold exceeded 10 Plcp UAS 24 hour threshold exceeded")
_Cds3PlcpBip8CVCurrent_Type = Counter32
_Cds3PlcpBip8CVCurrent_Object = MibTableColumn
cds3PlcpBip8CVCurrent = _Cds3PlcpBip8CVCurrent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 2, 1, 3),
    _Cds3PlcpBip8CVCurrent_Type()
)
cds3PlcpBip8CVCurrent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3PlcpBip8CVCurrent.setStatus("current")
if mibBuilder.loadTexts:
    cds3PlcpBip8CVCurrent.setDescription("The number of BIP-8 code violations (CV) encountered by the line in the current 15 minute period.")
_Cds3PlcpBip8CV24HrBucket_Type = Counter32
_Cds3PlcpBip8CV24HrBucket_Object = MibTableColumn
cds3PlcpBip8CV24HrBucket = _Cds3PlcpBip8CV24HrBucket_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 2, 1, 4),
    _Cds3PlcpBip8CV24HrBucket_Type()
)
cds3PlcpBip8CV24HrBucket.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3PlcpBip8CV24HrBucket.setStatus("current")
if mibBuilder.loadTexts:
    cds3PlcpBip8CV24HrBucket.setDescription("The number of BIP-8 CVs encountered by the line in the last 24 hours.")
_Cds3PlcpBip8ESCurrent_Type = Counter32
_Cds3PlcpBip8ESCurrent_Object = MibTableColumn
cds3PlcpBip8ESCurrent = _Cds3PlcpBip8ESCurrent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 2, 1, 5),
    _Cds3PlcpBip8ESCurrent_Type()
)
cds3PlcpBip8ESCurrent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3PlcpBip8ESCurrent.setStatus("current")
if mibBuilder.loadTexts:
    cds3PlcpBip8ESCurrent.setDescription("The number of BIP-8 Errored Seconds(ES) encountered by the line in the current 15 minute period.")
_Cds3PlcpBip8ES24HrBucket_Type = Counter32
_Cds3PlcpBip8ES24HrBucket_Object = MibTableColumn
cds3PlcpBip8ES24HrBucket = _Cds3PlcpBip8ES24HrBucket_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 2, 1, 6),
    _Cds3PlcpBip8ES24HrBucket_Type()
)
cds3PlcpBip8ES24HrBucket.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3PlcpBip8ES24HrBucket.setStatus("current")
if mibBuilder.loadTexts:
    cds3PlcpBip8ES24HrBucket.setDescription("The number of BIP-8 ES encountered by the line in the last 24 hour.")
_Cds3PlcpBip8SESCurrent_Type = Counter32
_Cds3PlcpBip8SESCurrent_Object = MibTableColumn
cds3PlcpBip8SESCurrent = _Cds3PlcpBip8SESCurrent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 2, 1, 7),
    _Cds3PlcpBip8SESCurrent_Type()
)
cds3PlcpBip8SESCurrent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3PlcpBip8SESCurrent.setStatus("current")
if mibBuilder.loadTexts:
    cds3PlcpBip8SESCurrent.setDescription("The number of BIP-8 Severely Errored Seconds(ES) encountered by the line in the current 15 minute period.")
_Cds3PlcpBip8SES24HrBucket_Type = Counter32
_Cds3PlcpBip8SES24HrBucket_Object = MibTableColumn
cds3PlcpBip8SES24HrBucket = _Cds3PlcpBip8SES24HrBucket_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 2, 1, 8),
    _Cds3PlcpBip8SES24HrBucket_Type()
)
cds3PlcpBip8SES24HrBucket.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3PlcpBip8SES24HrBucket.setStatus("current")
if mibBuilder.loadTexts:
    cds3PlcpBip8SES24HrBucket.setDescription("The number of BIP-8 SES encountered by the line in the last 24 hour.")
_Cds3PlcpSEFSCurrent_Type = Counter32
_Cds3PlcpSEFSCurrent_Object = MibTableColumn
cds3PlcpSEFSCurrent = _Cds3PlcpSEFSCurrent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 2, 1, 9),
    _Cds3PlcpSEFSCurrent_Type()
)
cds3PlcpSEFSCurrent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3PlcpSEFSCurrent.setStatus("current")
if mibBuilder.loadTexts:
    cds3PlcpSEFSCurrent.setDescription("The number of BIP-8 Severely Errored Framing Seconds(SEFS) encountered by the line in the current 15-minute period.")
_Cds3PlcpSEFS24HrBucket_Type = Counter32
_Cds3PlcpSEFS24HrBucket_Object = MibTableColumn
cds3PlcpSEFS24HrBucket = _Cds3PlcpSEFS24HrBucket_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 2, 1, 10),
    _Cds3PlcpSEFS24HrBucket_Type()
)
cds3PlcpSEFS24HrBucket.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3PlcpSEFS24HrBucket.setStatus("current")
if mibBuilder.loadTexts:
    cds3PlcpSEFS24HrBucket.setDescription("The number of BIP-8 SEFS encountered by the line in the last 24 hour.")
_Cds3PlcpUASCurrent_Type = Counter32
_Cds3PlcpUASCurrent_Object = MibTableColumn
cds3PlcpUASCurrent = _Cds3PlcpUASCurrent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 2, 1, 11),
    _Cds3PlcpUASCurrent_Type()
)
cds3PlcpUASCurrent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3PlcpUASCurrent.setStatus("current")
if mibBuilder.loadTexts:
    cds3PlcpUASCurrent.setDescription("The number of Unavailable Seconds(UAS) encountered by the line in the current 15-minute period.")
_Cds3PlcpUAS24HrBucket_Type = Counter32
_Cds3PlcpUAS24HrBucket_Object = MibTableColumn
cds3PlcpUAS24HrBucket = _Cds3PlcpUAS24HrBucket_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 2, 2, 1, 12),
    _Cds3PlcpUAS24HrBucket_Type()
)
cds3PlcpUAS24HrBucket.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3PlcpUAS24HrBucket.setStatus("current")
if mibBuilder.loadTexts:
    cds3PlcpUAS24HrBucket.setDescription("The number of BIP-8 UAS encountered by the line in the last 24 hour.")
_Cds3Stats_ObjectIdentity = ObjectIdentity
cds3Stats = _Cds3Stats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3)
)
_Cds3StatsTable_Object = MibTable
cds3StatsTable = _Cds3StatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cds3StatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cds3StatsTable.setDescription("T3/E3 Statistics table. This table maintains the number of times the line encountered Loss of Signal(LOS), out of frame(LOF), Alarm Indication signals(AIS), Remote alarm indications(RAI), C-bit coding violations(CCV), Framing Errors(FE), from the time it is up. Line fails and goes down as a result of failures. When the line is brought back up again by the user the error statistics are cleared.")
_Cds3StatsEntry_Object = MibTableRow
cds3StatsEntry = _Cds3StatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 1, 1)
)
cds3StatsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cds3StatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cds3StatsEntry.setDescription("An entry in the T3/E3 Statistics table. Statistics are gathered for each existing T3/E3 line. An entry is created automatically for each T3/E3 line that is activated.")
_Cds3RcvLOSCount_Type = Counter32
_Cds3RcvLOSCount_Object = MibTableColumn
cds3RcvLOSCount = _Cds3RcvLOSCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 1, 1, 1),
    _Cds3RcvLOSCount_Type()
)
cds3RcvLOSCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3RcvLOSCount.setStatus("current")
if mibBuilder.loadTexts:
    cds3RcvLOSCount.setDescription("The number of times Loss of Signal was detected with or without integrating to LOS alarm.")
_Cds3RcvOOFCount_Type = Counter32
_Cds3RcvOOFCount_Object = MibTableColumn
cds3RcvOOFCount = _Cds3RcvOOFCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 1, 1, 2),
    _Cds3RcvOOFCount_Type()
)
cds3RcvOOFCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3RcvOOFCount.setStatus("current")
if mibBuilder.loadTexts:
    cds3RcvOOFCount.setDescription("The number of times Out of Frame was detected with or without integrating to OOF alarm.")
_Cds3RAICount_Type = Counter32
_Cds3RAICount_Object = MibTableColumn
cds3RAICount = _Cds3RAICount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 1, 1, 3),
    _Cds3RAICount_Type()
)
cds3RAICount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3RAICount.setStatus("current")
if mibBuilder.loadTexts:
    cds3RAICount.setDescription("The number of timesRemote Alarm Indication was detected with or without integrating to RAI alarm.")
_Cds3CCVCount_Type = Counter32
_Cds3CCVCount_Object = MibTableColumn
cds3CCVCount = _Cds3CCVCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 1, 1, 4),
    _Cds3CCVCount_Type()
)
cds3CCVCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3CCVCount.setStatus("current")
if mibBuilder.loadTexts:
    cds3CCVCount.setDescription("The counter associated with the number of C-Bit Coding Violations encountered by a T3/E3 interface.")
_Cds3FECount_Type = Counter32
_Cds3FECount_Object = MibTableColumn
cds3FECount = _Cds3FECount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 1, 1, 5),
    _Cds3FECount_Type()
)
cds3FECount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3FECount.setStatus("current")
if mibBuilder.loadTexts:
    cds3FECount.setDescription("The number of Framing Errors encountered by a T3/E3 interface.")
_Cds3EXZSCount_Type = Counter32
_Cds3EXZSCount_Object = MibTableColumn
cds3EXZSCount = _Cds3EXZSCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 1, 1, 6),
    _Cds3EXZSCount_Type()
)
cds3EXZSCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3EXZSCount.setStatus("current")
if mibBuilder.loadTexts:
    cds3EXZSCount.setReference("RFC2496 Section 2.4.1.")
if mibBuilder.loadTexts:
    cds3EXZSCount.setDescription("The number of Excessive Zeros(EXZ) by a T3/E3 interface. An EXZ is the occurrence of any string of zeros having length equal to or greater than 3 for B3ZS, or any string of zeros having length greater than 4 for HDB3.")
_Cds3LCVCount_Type = Counter32
_Cds3LCVCount_Object = MibTableColumn
cds3LCVCount = _Cds3LCVCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 1, 1, 7),
    _Cds3LCVCount_Type()
)
cds3LCVCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3LCVCount.setStatus("current")
if mibBuilder.loadTexts:
    cds3LCVCount.setReference("RFC2496 Section 2.4.1.")
if mibBuilder.loadTexts:
    cds3LCVCount.setDescription("The count of both BPVs(Bipolar Violations) and EXZs(Excessive Zeros) encountered by a T3/E3 interface.An EXZ increments the LCV by one regardless of the length of the zero string.")
_Cds3PCVCount_Type = Counter32
_Cds3PCVCount_Object = MibTableColumn
cds3PCVCount = _Cds3PCVCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 1, 1, 8),
    _Cds3PCVCount_Type()
)
cds3PCVCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3PCVCount.setStatus("current")
if mibBuilder.loadTexts:
    cds3PCVCount.setReference("RFC2496 Section 2.4.1.")
if mibBuilder.loadTexts:
    cds3PCVCount.setDescription("This is the count of P-bit Coding Violation(PCV) error event encountered by DS3 interface. For all DS3 applications, a coding violation error event is a P-bit Parity Error(PERR) event. The parity errors occur when the calculated parity in the information bits of the DS3 frame does not match up with an expected parity value.")
_Cds3CPECount_Type = Counter32
_Cds3CPECount_Object = MibTableColumn
cds3CPECount = _Cds3CPECount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 1, 1, 9),
    _Cds3CPECount_Type()
)
cds3CPECount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3CPECount.setStatus("current")
if mibBuilder.loadTexts:
    cds3CPECount.setDescription("The number of C-bit parity errors(CPERR) on a DS3 interface. This value is calculated over noninformation bits in the DS3 frame.")
_Cds3FEBECount_Type = Counter32
_Cds3FEBECount_Object = MibTableColumn
cds3FEBECount = _Cds3FEBECount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 1, 1, 10),
    _Cds3FEBECount_Type()
)
cds3FEBECount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3FEBECount.setStatus("current")
if mibBuilder.loadTexts:
    cds3FEBECount.setDescription("The number of Far End Block Errors(FEBE) encountered by a T3/E3 interface.These include frame alignment errors, multiframe alignment errors, and C-bit parity errors. These errors are generated by the transmitter at the far end, and indicate that the transmitter,cabling or the upstream node is faulty.")
_Cds3RcvAISCount_Type = Counter32
_Cds3RcvAISCount_Object = MibTableColumn
cds3RcvAISCount = _Cds3RcvAISCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 1, 1, 11),
    _Cds3RcvAISCount_Type()
)
cds3RcvAISCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3RcvAISCount.setStatus("current")
if mibBuilder.loadTexts:
    cds3RcvAISCount.setReference("RFC2496 Section 2.4.3.")
if mibBuilder.loadTexts:
    cds3RcvAISCount.setDescription("The number of times Alarm Indication Signals(AIS) were detected. The AIS indicates that an upstream failure has been detected by the far end.")
_Cds3PlcpStatsTable_Object = MibTable
cds3PlcpStatsTable = _Cds3PlcpStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 2)
)
if mibBuilder.loadTexts:
    cds3PlcpStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cds3PlcpStatsTable.setDescription("T3 Plcp Statistics table. This table maintains the errors encountered by the T3 line with Plcp frame format selected, from the time the line is up.Line fails and goes down as a result of failures. When the line is brought back up again by the user after eliminating the error conditions, the statistics are cleared.")
_Cds3PlcpStatsEntry_Object = MibTableRow
cds3PlcpStatsEntry = _Cds3PlcpStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 2, 1)
)
cds3PlcpStatsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cds3PlcpStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cds3PlcpStatsEntry.setDescription("An entry in the T3 Plcp Stats table. Statistics are gathered for each existing T3 line with PLCP frame format selected. An entry is created automatically and is indexed by the T3 line number.")
_Cds3PlcpRcvBip8Count_Type = Counter32
_Cds3PlcpRcvBip8Count_Object = MibTableColumn
cds3PlcpRcvBip8Count = _Cds3PlcpRcvBip8Count_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 2, 1, 1),
    _Cds3PlcpRcvBip8Count_Type()
)
cds3PlcpRcvBip8Count.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3PlcpRcvBip8Count.setStatus("current")
if mibBuilder.loadTexts:
    cds3PlcpRcvBip8Count.setDescription("The number of of BIP-8 errors encountered by the line.")
_Cds3PlcpRcvOOFCount_Type = Counter32
_Cds3PlcpRcvOOFCount_Object = MibTableColumn
cds3PlcpRcvOOFCount = _Cds3PlcpRcvOOFCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 2, 1, 2),
    _Cds3PlcpRcvOOFCount_Type()
)
cds3PlcpRcvOOFCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3PlcpRcvOOFCount.setStatus("current")
if mibBuilder.loadTexts:
    cds3PlcpRcvOOFCount.setDescription("The number of times Out of Frame(OOF) was detected with or without integrating to OOF alarm.")
_Cds3PlcpRcvRAICount_Type = Counter32
_Cds3PlcpRcvRAICount_Object = MibTableColumn
cds3PlcpRcvRAICount = _Cds3PlcpRcvRAICount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 2, 1, 3),
    _Cds3PlcpRcvRAICount_Type()
)
cds3PlcpRcvRAICount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3PlcpRcvRAICount.setStatus("current")
if mibBuilder.loadTexts:
    cds3PlcpRcvRAICount.setDescription("The number of times Remote Alarm Indication(RAI) was detected with or without integrating to RAI alarm.")
_Cds3PlcpFECount_Type = Counter32
_Cds3PlcpFECount_Object = MibTableColumn
cds3PlcpFECount = _Cds3PlcpFECount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 2, 1, 4),
    _Cds3PlcpFECount_Type()
)
cds3PlcpFECount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3PlcpFECount.setStatus("current")
if mibBuilder.loadTexts:
    cds3PlcpFECount.setDescription("The number of Framing Errors detected.")
_Cds3PlcpFESecCount_Type = Counter32
_Cds3PlcpFESecCount_Object = MibTableColumn
cds3PlcpFESecCount = _Cds3PlcpFESecCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 2, 1, 5),
    _Cds3PlcpFESecCount_Type()
)
cds3PlcpFESecCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3PlcpFESecCount.setStatus("current")
if mibBuilder.loadTexts:
    cds3PlcpFESecCount.setDescription("The number of Framing Error errored seconds.")
_Cds3PlcpSEFSecCount_Type = Counter32
_Cds3PlcpSEFSecCount_Object = MibTableColumn
cds3PlcpSEFSecCount = _Cds3PlcpSEFSecCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 2, 1, 6),
    _Cds3PlcpSEFSecCount_Type()
)
cds3PlcpSEFSecCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3PlcpSEFSecCount.setStatus("current")
if mibBuilder.loadTexts:
    cds3PlcpSEFSecCount.setDescription("The number of Severely errored Framing error seconds.")
_Cds3PlcpFEBECount_Type = Counter32
_Cds3PlcpFEBECount_Object = MibTableColumn
cds3PlcpFEBECount = _Cds3PlcpFEBECount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 2, 1, 7),
    _Cds3PlcpFEBECount_Type()
)
cds3PlcpFEBECount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3PlcpFEBECount.setStatus("current")
if mibBuilder.loadTexts:
    cds3PlcpFEBECount.setDescription("The count of Far End Block Errors (FEBE) detected.")
_Cds3PlcpFEBESecCount_Type = Counter32
_Cds3PlcpFEBESecCount_Object = MibTableColumn
cds3PlcpFEBESecCount = _Cds3PlcpFEBESecCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 2, 1, 8),
    _Cds3PlcpFEBESecCount_Type()
)
cds3PlcpFEBESecCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3PlcpFEBESecCount.setStatus("current")
if mibBuilder.loadTexts:
    cds3PlcpFEBESecCount.setDescription("The number of FEBE errored seconds.")
_Cds3PlcpSEFEBESecCount_Type = Counter32
_Cds3PlcpSEFEBESecCount_Object = MibTableColumn
cds3PlcpSEFEBESecCount = _Cds3PlcpSEFEBESecCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 2, 1, 9),
    _Cds3PlcpSEFEBESecCount_Type()
)
cds3PlcpSEFEBESecCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3PlcpSEFEBESecCount.setStatus("current")
if mibBuilder.loadTexts:
    cds3PlcpSEFEBESecCount.setDescription("The number of Severely errored FEBE seconds.")
_Cds3IntervalTable_Object = MibTable
cds3IntervalTable = _Cds3IntervalTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 4)
)
if mibBuilder.loadTexts:
    cds3IntervalTable.setStatus("current")
if mibBuilder.loadTexts:
    cds3IntervalTable.setDescription("The DS3 interface interval table.")
_Cds3IntervalEntry_Object = MibTableRow
cds3IntervalEntry = _Cds3IntervalEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 4, 1)
)
cds3IntervalEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-DS3-MIB", "cds3IntervalNumber"),
)
if mibBuilder.loadTexts:
    cds3IntervalEntry.setStatus("current")
if mibBuilder.loadTexts:
    cds3IntervalEntry.setDescription("An entry in the T3/E3 current interval table.")


class _Cds3IntervalNumber_Type(Integer32):
    """Custom type cds3IntervalNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_Cds3IntervalNumber_Type.__name__ = "Integer32"
_Cds3IntervalNumber_Object = MibTableColumn
cds3IntervalNumber = _Cds3IntervalNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 4, 1, 1),
    _Cds3IntervalNumber_Type()
)
cds3IntervalNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3IntervalNumber.setStatus("current")
if mibBuilder.loadTexts:
    cds3IntervalNumber.setDescription("A number between 0 and 96, where 1 is the most recently completed 15 minute interval and 96 is the 15 minute interval completed 23 hours and 45 minutes prior to interval number 1. Interval number 0 refers to the current 15 minute data.")
_Cds3IntervalLSESs_Type = Counter32
_Cds3IntervalLSESs_Object = MibTableColumn
cds3IntervalLSESs = _Cds3IntervalLSESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 4, 1, 2),
    _Cds3IntervalLSESs_Type()
)
cds3IntervalLSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3IntervalLSESs.setStatus("current")
if mibBuilder.loadTexts:
    cds3IntervalLSESs.setDescription("The number of LSESs encountered by the line in 15 minute interval.")
_Cds3Current24HrTable_Object = MibTable
cds3Current24HrTable = _Cds3Current24HrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 5)
)
if mibBuilder.loadTexts:
    cds3Current24HrTable.setStatus("current")
if mibBuilder.loadTexts:
    cds3Current24HrTable.setDescription("The DS3 interface current 24 hour table. This table contains counters for current 24 hour interval. Threshold on this counters are configured through cds3AlarmConfigTable table. 24 hour interval is aligned to wall clock.")
_Cds3Current24HrEntry_Object = MibTableRow
cds3Current24HrEntry = _Cds3Current24HrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 5, 1)
)
cds3Current24HrEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cds3Current24HrEntry.setStatus("current")
if mibBuilder.loadTexts:
    cds3Current24HrEntry.setDescription("An entry in the T3/E3 current 24 hour counter table. The entries are automatically created for an ifType value of 'ds3'(30), when interface is made active.")
_Cds3LCVCurrent24Hr_Type = Counter32
_Cds3LCVCurrent24Hr_Object = MibTableColumn
cds3LCVCurrent24Hr = _Cds3LCVCurrent24Hr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 5, 1, 1),
    _Cds3LCVCurrent24Hr_Type()
)
cds3LCVCurrent24Hr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3LCVCurrent24Hr.setStatus("current")
if mibBuilder.loadTexts:
    cds3LCVCurrent24Hr.setDescription("The number of LCVs encountered by the line since the start of current 24 hour period.")
_Cds3LESCurrent24Hr_Type = Counter32
_Cds3LESCurrent24Hr_Object = MibTableColumn
cds3LESCurrent24Hr = _Cds3LESCurrent24Hr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 5, 1, 2),
    _Cds3LESCurrent24Hr_Type()
)
cds3LESCurrent24Hr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3LESCurrent24Hr.setStatus("current")
if mibBuilder.loadTexts:
    cds3LESCurrent24Hr.setDescription("The number LESs encountered by the line since the start of current 24 hour period.")
_Cds3PCVCurrent24Hr_Type = Counter32
_Cds3PCVCurrent24Hr_Object = MibTableColumn
cds3PCVCurrent24Hr = _Cds3PCVCurrent24Hr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 5, 1, 3),
    _Cds3PCVCurrent24Hr_Type()
)
cds3PCVCurrent24Hr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3PCVCurrent24Hr.setStatus("current")
if mibBuilder.loadTexts:
    cds3PCVCurrent24Hr.setDescription("The number PCVs encountered by the line since the start of current 24 hour period.")
_Cds3PESCurrent24Hr_Type = Counter32
_Cds3PESCurrent24Hr_Object = MibTableColumn
cds3PESCurrent24Hr = _Cds3PESCurrent24Hr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 5, 1, 4),
    _Cds3PESCurrent24Hr_Type()
)
cds3PESCurrent24Hr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3PESCurrent24Hr.setStatus("current")
if mibBuilder.loadTexts:
    cds3PESCurrent24Hr.setDescription("The number of PESs encountered by the line since the start of current 24 hour period.")
_Cds3PSESCurrent24Hr_Type = Counter32
_Cds3PSESCurrent24Hr_Object = MibTableColumn
cds3PSESCurrent24Hr = _Cds3PSESCurrent24Hr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 5, 1, 5),
    _Cds3PSESCurrent24Hr_Type()
)
cds3PSESCurrent24Hr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3PSESCurrent24Hr.setStatus("current")
if mibBuilder.loadTexts:
    cds3PSESCurrent24Hr.setDescription("The number of PSESs encountered by the line since the start of current 24 hour period.")
_Cds3SEFSCurrent24Hr_Type = Counter32
_Cds3SEFSCurrent24Hr_Object = MibTableColumn
cds3SEFSCurrent24Hr = _Cds3SEFSCurrent24Hr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 5, 1, 6),
    _Cds3SEFSCurrent24Hr_Type()
)
cds3SEFSCurrent24Hr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3SEFSCurrent24Hr.setStatus("current")
if mibBuilder.loadTexts:
    cds3SEFSCurrent24Hr.setDescription("The number of SEFSs encountered by the line since the start of the current 24 hour period.")
_Cds3UASCurrent24Hr_Type = Counter32
_Cds3UASCurrent24Hr_Object = MibTableColumn
cds3UASCurrent24Hr = _Cds3UASCurrent24Hr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 5, 1, 7),
    _Cds3UASCurrent24Hr_Type()
)
cds3UASCurrent24Hr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3UASCurrent24Hr.setStatus("current")
if mibBuilder.loadTexts:
    cds3UASCurrent24Hr.setDescription("The number of UASs encountered by the line since the start of current 24 hour period.")
_Cds3CCVCurrent24Hr_Type = Counter32
_Cds3CCVCurrent24Hr_Object = MibTableColumn
cds3CCVCurrent24Hr = _Cds3CCVCurrent24Hr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 5, 1, 8),
    _Cds3CCVCurrent24Hr_Type()
)
cds3CCVCurrent24Hr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3CCVCurrent24Hr.setStatus("current")
if mibBuilder.loadTexts:
    cds3CCVCurrent24Hr.setDescription("The number CCVs encounterd by the line since the start of current 24 hour period.")
_Cds3CESCurrent24Hr_Type = Counter32
_Cds3CESCurrent24Hr_Object = MibTableColumn
cds3CESCurrent24Hr = _Cds3CESCurrent24Hr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 5, 1, 9),
    _Cds3CESCurrent24Hr_Type()
)
cds3CESCurrent24Hr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3CESCurrent24Hr.setStatus("current")
if mibBuilder.loadTexts:
    cds3CESCurrent24Hr.setDescription("The number of CESs encountered by the line since the start of current 24 hour period.")
_Cds3CSESCurrent24Hr_Type = Counter32
_Cds3CSESCurrent24Hr_Object = MibTableColumn
cds3CSESCurrent24Hr = _Cds3CSESCurrent24Hr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 5, 1, 10),
    _Cds3CSESCurrent24Hr_Type()
)
cds3CSESCurrent24Hr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3CSESCurrent24Hr.setStatus("current")
if mibBuilder.loadTexts:
    cds3CSESCurrent24Hr.setDescription("The number of CSESs encountered by the line since th start of current 24 hour period.")
_Cds3LSESCurrent24Hr_Type = Counter32
_Cds3LSESCurrent24Hr_Object = MibTableColumn
cds3LSESCurrent24Hr = _Cds3LSESCurrent24Hr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 5, 1, 11),
    _Cds3LSESCurrent24Hr_Type()
)
cds3LSESCurrent24Hr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3LSESCurrent24Hr.setStatus("current")
if mibBuilder.loadTexts:
    cds3LSESCurrent24Hr.setDescription("The number of LSESs (Line severedly errored seconds) encountered by the line since the start of current 24 hour period.")
_Cds3Previous24HrTable_Object = MibTable
cds3Previous24HrTable = _Cds3Previous24HrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 6)
)
if mibBuilder.loadTexts:
    cds3Previous24HrTable.setStatus("current")
if mibBuilder.loadTexts:
    cds3Previous24HrTable.setDescription("The DS3 interface previous 24 hour table. This table contains counters for previous 24 hour interval. Implementation of this table is optional.")
_Cds3Previous24HrEntry_Object = MibTableRow
cds3Previous24HrEntry = _Cds3Previous24HrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 6, 1)
)
cds3Previous24HrEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cds3Previous24HrEntry.setStatus("current")
if mibBuilder.loadTexts:
    cds3Previous24HrEntry.setDescription("An entry in the T3/E3 current 24 hour counter table. The entries are automatically created for an ifType value of ds3(30), when interface is made active.")
_Cds3LCVPrevious24Hr_Type = Counter32
_Cds3LCVPrevious24Hr_Object = MibTableColumn
cds3LCVPrevious24Hr = _Cds3LCVPrevious24Hr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 6, 1, 1),
    _Cds3LCVPrevious24Hr_Type()
)
cds3LCVPrevious24Hr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3LCVPrevious24Hr.setStatus("current")
if mibBuilder.loadTexts:
    cds3LCVPrevious24Hr.setDescription("The number of LCVs encountered by the line in the previous 24 hour period.")
_Cds3LESPrevious24Hr_Type = Counter32
_Cds3LESPrevious24Hr_Object = MibTableColumn
cds3LESPrevious24Hr = _Cds3LESPrevious24Hr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 6, 1, 2),
    _Cds3LESPrevious24Hr_Type()
)
cds3LESPrevious24Hr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3LESPrevious24Hr.setStatus("current")
if mibBuilder.loadTexts:
    cds3LESPrevious24Hr.setDescription("The number LESs encountered by the line in the previous 24 hour period.")
_Cds3PCVPrevious24Hr_Type = Counter32
_Cds3PCVPrevious24Hr_Object = MibTableColumn
cds3PCVPrevious24Hr = _Cds3PCVPrevious24Hr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 6, 1, 3),
    _Cds3PCVPrevious24Hr_Type()
)
cds3PCVPrevious24Hr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3PCVPrevious24Hr.setStatus("current")
if mibBuilder.loadTexts:
    cds3PCVPrevious24Hr.setDescription("The number PCVs encountered by the line in the previous 24 hour period.")
_Cds3PESPrevious24Hr_Type = Counter32
_Cds3PESPrevious24Hr_Object = MibTableColumn
cds3PESPrevious24Hr = _Cds3PESPrevious24Hr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 6, 1, 4),
    _Cds3PESPrevious24Hr_Type()
)
cds3PESPrevious24Hr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3PESPrevious24Hr.setStatus("current")
if mibBuilder.loadTexts:
    cds3PESPrevious24Hr.setDescription("The number of PESs encountered by the line in the previous 24 hour period.")
_Cds3PSESPrevious24Hr_Type = Counter32
_Cds3PSESPrevious24Hr_Object = MibTableColumn
cds3PSESPrevious24Hr = _Cds3PSESPrevious24Hr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 6, 1, 5),
    _Cds3PSESPrevious24Hr_Type()
)
cds3PSESPrevious24Hr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3PSESPrevious24Hr.setStatus("current")
if mibBuilder.loadTexts:
    cds3PSESPrevious24Hr.setDescription("The number of PSESs encountered by the line in the previous 24 hour period.")
_Cds3SEFSPrevious24Hr_Type = Counter32
_Cds3SEFSPrevious24Hr_Object = MibTableColumn
cds3SEFSPrevious24Hr = _Cds3SEFSPrevious24Hr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 6, 1, 6),
    _Cds3SEFSPrevious24Hr_Type()
)
cds3SEFSPrevious24Hr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3SEFSPrevious24Hr.setStatus("current")
if mibBuilder.loadTexts:
    cds3SEFSPrevious24Hr.setDescription("The number of SEFSs encountered by the line in the start of the current 24 hour period.")
_Cds3UASPrevious24Hr_Type = Counter32
_Cds3UASPrevious24Hr_Object = MibTableColumn
cds3UASPrevious24Hr = _Cds3UASPrevious24Hr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 6, 1, 7),
    _Cds3UASPrevious24Hr_Type()
)
cds3UASPrevious24Hr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3UASPrevious24Hr.setStatus("current")
if mibBuilder.loadTexts:
    cds3UASPrevious24Hr.setDescription("The number of UASs encountered by the line in the previous 24 hour period.")
_Cds3CCVPrevious24Hr_Type = Counter32
_Cds3CCVPrevious24Hr_Object = MibTableColumn
cds3CCVPrevious24Hr = _Cds3CCVPrevious24Hr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 6, 1, 8),
    _Cds3CCVPrevious24Hr_Type()
)
cds3CCVPrevious24Hr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3CCVPrevious24Hr.setStatus("current")
if mibBuilder.loadTexts:
    cds3CCVPrevious24Hr.setDescription("The number CCVs encounterd by the line in the previous 24 hour period.")
_Cds3CESPrevious24Hr_Type = Counter32
_Cds3CESPrevious24Hr_Object = MibTableColumn
cds3CESPrevious24Hr = _Cds3CESPrevious24Hr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 6, 1, 9),
    _Cds3CESPrevious24Hr_Type()
)
cds3CESPrevious24Hr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3CESPrevious24Hr.setStatus("current")
if mibBuilder.loadTexts:
    cds3CESPrevious24Hr.setDescription("The number of CESs encountered by the line in the previous 24 hour period.")
_Cds3CSESPrevious24Hr_Type = Counter32
_Cds3CSESPrevious24Hr_Object = MibTableColumn
cds3CSESPrevious24Hr = _Cds3CSESPrevious24Hr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 6, 1, 10),
    _Cds3CSESPrevious24Hr_Type()
)
cds3CSESPrevious24Hr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3CSESPrevious24Hr.setStatus("current")
if mibBuilder.loadTexts:
    cds3CSESPrevious24Hr.setDescription("The number of CSESs encountered by the line in the previous 24 hour period.")
_Cds3LSESPrevious24Hr_Type = Counter32
_Cds3LSESPrevious24Hr_Object = MibTableColumn
cds3LSESPrevious24Hr = _Cds3LSESPrevious24Hr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 1, 3, 6, 1, 11),
    _Cds3LSESPrevious24Hr_Type()
)
cds3LSESPrevious24Hr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cds3LSESPrevious24Hr.setStatus("current")
if mibBuilder.loadTexts:
    cds3LSESPrevious24Hr.setDescription("The number of LSESs encountered by the line in the previous 24 hour period.")
_CiscoDs3MIBConformance_ObjectIdentity = ObjectIdentity
ciscoDs3MIBConformance = _CiscoDs3MIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 8)
)
_CiscoDs3MIBCompliances_ObjectIdentity = ObjectIdentity
ciscoDs3MIBCompliances = _CiscoDs3MIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 8, 1)
)
_CiscoDs3MIBGroups_ObjectIdentity = ObjectIdentity
ciscoDs3MIBGroups = _CiscoDs3MIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 8, 2)
)

# Managed Objects groups

ciscoDs3ConfMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 8, 2, 1)
)
ciscoDs3ConfMIBGroup.setObjects(
      *(("CISCO-DS3-MIB", "cds3LineType"),
        ("CISCO-DS3-MIB", "cds3LineAIScBitsCheck"),
        ("CISCO-DS3-MIB", "cds3LineRcvFEACValidation"),
        ("CISCO-DS3-MIB", "cds3LineOOFCriteria"),
        ("CISCO-DS3-MIB", "cds3TraceToTransmit"),
        ("CISCO-DS3-MIB", "cds3TraceToExpect"),
        ("CISCO-DS3-MIB", "cds3TraceAlarm"),
        ("CISCO-DS3-MIB", "cds3InternalEqualizer"),
        ("CISCO-DS3-MIB", "cds3NearEndLineLoopbackStatus"),
        ("CISCO-DS3-MIB", "cds3FarEndLineLoopbackStatus"))
)
if mibBuilder.loadTexts:
    ciscoDs3ConfMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDs3ConfMIBGroup.setDescription("Collection of DS3/E3 line related configuration parameters.")

cds3StatsMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 8, 2, 2)
)
cds3StatsMIBGroup.setObjects(
      *(("CISCO-DS3-MIB", "cds3RcvLOSCount"),
        ("CISCO-DS3-MIB", "cds3RcvOOFCount"),
        ("CISCO-DS3-MIB", "cds3RAICount"),
        ("CISCO-DS3-MIB", "cds3CCVCount"),
        ("CISCO-DS3-MIB", "cds3FECount"),
        ("CISCO-DS3-MIB", "cds3EXZSCount"),
        ("CISCO-DS3-MIB", "cds3LCVCount"),
        ("CISCO-DS3-MIB", "cds3PCVCount"),
        ("CISCO-DS3-MIB", "cds3CPECount"),
        ("CISCO-DS3-MIB", "cds3FEBECount"),
        ("CISCO-DS3-MIB", "cds3RcvAISCount"))
)
if mibBuilder.loadTexts:
    cds3StatsMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    cds3StatsMIBGroup.setDescription("Collection of DS3/E3 line related real time counters.")

ciscoDs3AlarmMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 8, 2, 3)
)
ciscoDs3AlarmMIBGroup.setObjects(
      *(("CISCO-DS3-MIB", "cds3NEAlarmUpCount"),
        ("CISCO-DS3-MIB", "cds3NEAlarmDownCount"),
        ("CISCO-DS3-MIB", "cds3NEAlarmThreshold"),
        ("CISCO-DS3-MIB", "cds3FEAlarmUpCount"),
        ("CISCO-DS3-MIB", "cds3FEAlarmDownCount"),
        ("CISCO-DS3-MIB", "cds3FEAlarmThreshold"),
        ("CISCO-DS3-MIB", "cds3StatisticalAlarmSeverity"),
        ("CISCO-DS3-MIB", "cds3LCV15MinThreshold"),
        ("CISCO-DS3-MIB", "cds3LCV24HrThreshold"),
        ("CISCO-DS3-MIB", "cds3LES15MinThreshold"),
        ("CISCO-DS3-MIB", "cds3LES24HrThreshold"),
        ("CISCO-DS3-MIB", "cds3PCV15MinThreshold"),
        ("CISCO-DS3-MIB", "cds3PCV24HrThreshold"),
        ("CISCO-DS3-MIB", "cds3PES15MinThreshold"),
        ("CISCO-DS3-MIB", "cds3PES24HrThreshold"),
        ("CISCO-DS3-MIB", "cds3PSES15MinThreshold"),
        ("CISCO-DS3-MIB", "cds3PSES24HrThreshold"),
        ("CISCO-DS3-MIB", "cds3SEFS15MinThreshold"),
        ("CISCO-DS3-MIB", "cds3SEFS24HrThreshold"),
        ("CISCO-DS3-MIB", "cds3UAS15MinThreshold"),
        ("CISCO-DS3-MIB", "cds3UAS24HrThreshold"),
        ("CISCO-DS3-MIB", "cds3CCV15MinThreshold"),
        ("CISCO-DS3-MIB", "cds3CCV24HrThreshold"),
        ("CISCO-DS3-MIB", "cds3CES15MinThreshold"),
        ("CISCO-DS3-MIB", "cds3CES24HrThreshold"),
        ("CISCO-DS3-MIB", "cds3CSES15MinThreshold"),
        ("CISCO-DS3-MIB", "cds3CSES24HrThreshold"),
        ("CISCO-DS3-MIB", "cds3LSES15MinThreshold"),
        ("CISCO-DS3-MIB", "cds3LSES24HrThreshold"),
        ("CISCO-DS3-MIB", "cds3LineStatisticalAlarmState"),
        ("CISCO-DS3-MIB", "cds3IntervalNumber"),
        ("CISCO-DS3-MIB", "cds3IntervalLSESs"),
        ("CISCO-DS3-MIB", "cds3LCVCurrent24Hr"),
        ("CISCO-DS3-MIB", "cds3LESCurrent24Hr"),
        ("CISCO-DS3-MIB", "cds3PCVCurrent24Hr"),
        ("CISCO-DS3-MIB", "cds3PESCurrent24Hr"),
        ("CISCO-DS3-MIB", "cds3PSESCurrent24Hr"),
        ("CISCO-DS3-MIB", "cds3SEFSCurrent24Hr"),
        ("CISCO-DS3-MIB", "cds3UASCurrent24Hr"),
        ("CISCO-DS3-MIB", "cds3CCVCurrent24Hr"),
        ("CISCO-DS3-MIB", "cds3CESCurrent24Hr"),
        ("CISCO-DS3-MIB", "cds3CSESCurrent24Hr"),
        ("CISCO-DS3-MIB", "cds3LSESCurrent24Hr"))
)
if mibBuilder.loadTexts:
    ciscoDs3AlarmMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDs3AlarmMIBGroup.setDescription("Collection of DS3/E3 related interval counters and threshold parameters.")

ciscoPlcpCounterMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 8, 2, 4)
)
ciscoPlcpCounterMIBGroup.setObjects(
      *(("CISCO-DS3-MIB", "cds3PlcpRcvBip8Count"),
        ("CISCO-DS3-MIB", "cds3PlcpRcvOOFCount"),
        ("CISCO-DS3-MIB", "cds3PlcpRcvRAICount"),
        ("CISCO-DS3-MIB", "cds3PlcpFECount"),
        ("CISCO-DS3-MIB", "cds3PlcpFESecCount"),
        ("CISCO-DS3-MIB", "cds3PlcpSEFSecCount"),
        ("CISCO-DS3-MIB", "cds3PlcpFEBECount"),
        ("CISCO-DS3-MIB", "cds3PlcpFEBESecCount"),
        ("CISCO-DS3-MIB", "cds3PlcpSEFEBESecCount"))
)
if mibBuilder.loadTexts:
    ciscoPlcpCounterMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPlcpCounterMIBGroup.setDescription("Collection of PLCP related real time counters.")

ciscoPlcpAlarmMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 8, 2, 5)
)
ciscoPlcpAlarmMIBGroup.setObjects(
      *(("CISCO-DS3-MIB", "cds3PlcpStatisticalAlarmSeverity"),
        ("CISCO-DS3-MIB", "cds3PlcpBip8CV15MinThreshold"),
        ("CISCO-DS3-MIB", "cds3PlcpBip8CV24HrThreshold"),
        ("CISCO-DS3-MIB", "cds3PlcpBip8ES15MinThreshold"),
        ("CISCO-DS3-MIB", "cds3PlcpBip8ES24HrThreshold"),
        ("CISCO-DS3-MIB", "cds3PlcpBip8SES15MinThreshold"),
        ("CISCO-DS3-MIB", "cds3PlcpBip8SES24HrThreshold"),
        ("CISCO-DS3-MIB", "cds3PlcpSEFS15MinThreshold"),
        ("CISCO-DS3-MIB", "cds3PlcpSEFS24HrThreshold"),
        ("CISCO-DS3-MIB", "cds3PlcpUAS15MinThreshold"),
        ("CISCO-DS3-MIB", "cds3PlcpUAS24HrThreshold"),
        ("CISCO-DS3-MIB", "cds3PlcpLineAlarmState"),
        ("CISCO-DS3-MIB", "cds3PlcpLineStatisticalAlarmState"),
        ("CISCO-DS3-MIB", "cds3PlcpBip8CVCurrent"),
        ("CISCO-DS3-MIB", "cds3PlcpBip8CV24HrBucket"),
        ("CISCO-DS3-MIB", "cds3PlcpBip8ESCurrent"),
        ("CISCO-DS3-MIB", "cds3PlcpBip8ES24HrBucket"),
        ("CISCO-DS3-MIB", "cds3PlcpBip8SESCurrent"),
        ("CISCO-DS3-MIB", "cds3PlcpBip8SES24HrBucket"),
        ("CISCO-DS3-MIB", "cds3PlcpSEFSCurrent"),
        ("CISCO-DS3-MIB", "cds3PlcpSEFS24HrBucket"),
        ("CISCO-DS3-MIB", "cds3PlcpUASCurrent"),
        ("CISCO-DS3-MIB", "cds3PlcpUAS24HrBucket"))
)
if mibBuilder.loadTexts:
    ciscoPlcpAlarmMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPlcpAlarmMIBGroup.setDescription("Collection of PLCP related interval counters and threshold parameters.")

ciscoDs3Previous24HrGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 8, 2, 6)
)
ciscoDs3Previous24HrGroup.setObjects(
      *(("CISCO-DS3-MIB", "cds3LCVPrevious24Hr"),
        ("CISCO-DS3-MIB", "cds3LESPrevious24Hr"),
        ("CISCO-DS3-MIB", "cds3PCVPrevious24Hr"),
        ("CISCO-DS3-MIB", "cds3PESPrevious24Hr"),
        ("CISCO-DS3-MIB", "cds3PSESPrevious24Hr"),
        ("CISCO-DS3-MIB", "cds3SEFSPrevious24Hr"),
        ("CISCO-DS3-MIB", "cds3UASPrevious24Hr"),
        ("CISCO-DS3-MIB", "cds3CCVPrevious24Hr"),
        ("CISCO-DS3-MIB", "cds3CESPrevious24Hr"),
        ("CISCO-DS3-MIB", "cds3CSESPrevious24Hr"),
        ("CISCO-DS3-MIB", "cds3LSESPrevious24Hr"))
)
if mibBuilder.loadTexts:
    ciscoDs3Previous24HrGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDs3Previous24HrGroup.setDescription("A collection DS3/E3 related previous 24 hour counters.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoDs3MIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 132, 8, 1, 1)
)
ciscoDs3MIBCompliance.setObjects(
      *(("CISCO-DS3-MIB", "ciscoDs3ConfMIBGroup"),
        ("CISCO-DS3-MIB", "cds3StatsMIBGroup"),
        ("CISCO-DS3-MIB", "ciscoDs3AlarmMIBGroup"),
        ("CISCO-DS3-MIB", "ciscoPlcpCounterMIBGroup"),
        ("CISCO-DS3-MIB", "ciscoDs3Previous24HrGroup"))
)
if mibBuilder.loadTexts:
    ciscoDs3MIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDs3MIBCompliance.setDescription("The Compliance statement for ciscoDs3 management group.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-DS3-MIB",
    **{"ciscoDs3MIB": ciscoDs3MIB,
       "ciscoDs3MIBObjects": ciscoDs3MIBObjects,
       "cds3Config": cds3Config,
       "cds3ConfigTable": cds3ConfigTable,
       "cds3ConfigEntry": cds3ConfigEntry,
       "cds3LineType": cds3LineType,
       "cds3LineAIScBitsCheck": cds3LineAIScBitsCheck,
       "cds3LineRcvFEACValidation": cds3LineRcvFEACValidation,
       "cds3LineOOFCriteria": cds3LineOOFCriteria,
       "cds3TraceToTransmit": cds3TraceToTransmit,
       "cds3TraceToExpect": cds3TraceToExpect,
       "cds3TraceAlarm": cds3TraceAlarm,
       "cds3InternalEqualizer": cds3InternalEqualizer,
       "cds3NearEndLineLoopbackStatus": cds3NearEndLineLoopbackStatus,
       "cds3FarEndLineLoopbackStatus": cds3FarEndLineLoopbackStatus,
       "cds3Alarm": cds3Alarm,
       "cds3AlarmConfig": cds3AlarmConfig,
       "cds3AlarmConfigTable": cds3AlarmConfigTable,
       "cds3AlarmConfigEntry": cds3AlarmConfigEntry,
       "cds3NEAlarmUpCount": cds3NEAlarmUpCount,
       "cds3NEAlarmDownCount": cds3NEAlarmDownCount,
       "cds3NEAlarmThreshold": cds3NEAlarmThreshold,
       "cds3FEAlarmUpCount": cds3FEAlarmUpCount,
       "cds3FEAlarmDownCount": cds3FEAlarmDownCount,
       "cds3FEAlarmThreshold": cds3FEAlarmThreshold,
       "cds3StatisticalAlarmSeverity": cds3StatisticalAlarmSeverity,
       "cds3LCV15MinThreshold": cds3LCV15MinThreshold,
       "cds3LCV24HrThreshold": cds3LCV24HrThreshold,
       "cds3LES15MinThreshold": cds3LES15MinThreshold,
       "cds3LES24HrThreshold": cds3LES24HrThreshold,
       "cds3PCV15MinThreshold": cds3PCV15MinThreshold,
       "cds3PCV24HrThreshold": cds3PCV24HrThreshold,
       "cds3PES15MinThreshold": cds3PES15MinThreshold,
       "cds3PES24HrThreshold": cds3PES24HrThreshold,
       "cds3PSES15MinThreshold": cds3PSES15MinThreshold,
       "cds3PSES24HrThreshold": cds3PSES24HrThreshold,
       "cds3SEFS15MinThreshold": cds3SEFS15MinThreshold,
       "cds3SEFS24HrThreshold": cds3SEFS24HrThreshold,
       "cds3UAS15MinThreshold": cds3UAS15MinThreshold,
       "cds3UAS24HrThreshold": cds3UAS24HrThreshold,
       "cds3CCV15MinThreshold": cds3CCV15MinThreshold,
       "cds3CCV24HrThreshold": cds3CCV24HrThreshold,
       "cds3CES15MinThreshold": cds3CES15MinThreshold,
       "cds3CES24HrThreshold": cds3CES24HrThreshold,
       "cds3CSES15MinThreshold": cds3CSES15MinThreshold,
       "cds3CSES24HrThreshold": cds3CSES24HrThreshold,
       "cds3LSES15MinThreshold": cds3LSES15MinThreshold,
       "cds3LSES24HrThreshold": cds3LSES24HrThreshold,
       "cds3LineStatisticalAlarmState": cds3LineStatisticalAlarmState,
       "cds3AlarmConfigPlcpTable": cds3AlarmConfigPlcpTable,
       "cds3AlarmConfigPlcpEntry": cds3AlarmConfigPlcpEntry,
       "cds3PlcpStatisticalAlarmSeverity": cds3PlcpStatisticalAlarmSeverity,
       "cds3PlcpBip8CV15MinThreshold": cds3PlcpBip8CV15MinThreshold,
       "cds3PlcpBip8CV24HrThreshold": cds3PlcpBip8CV24HrThreshold,
       "cds3PlcpBip8ES15MinThreshold": cds3PlcpBip8ES15MinThreshold,
       "cds3PlcpBip8ES24HrThreshold": cds3PlcpBip8ES24HrThreshold,
       "cds3PlcpBip8SES15MinThreshold": cds3PlcpBip8SES15MinThreshold,
       "cds3PlcpBip8SES24HrThreshold": cds3PlcpBip8SES24HrThreshold,
       "cds3PlcpSEFS15MinThreshold": cds3PlcpSEFS15MinThreshold,
       "cds3PlcpSEFS24HrThreshold": cds3PlcpSEFS24HrThreshold,
       "cds3PlcpUAS15MinThreshold": cds3PlcpUAS15MinThreshold,
       "cds3PlcpUAS24HrThreshold": cds3PlcpUAS24HrThreshold,
       "cds3AlarmPlcpTable": cds3AlarmPlcpTable,
       "cds3AlarmPlcpEntry": cds3AlarmPlcpEntry,
       "cds3PlcpLineAlarmState": cds3PlcpLineAlarmState,
       "cds3PlcpLineStatisticalAlarmState": cds3PlcpLineStatisticalAlarmState,
       "cds3PlcpBip8CVCurrent": cds3PlcpBip8CVCurrent,
       "cds3PlcpBip8CV24HrBucket": cds3PlcpBip8CV24HrBucket,
       "cds3PlcpBip8ESCurrent": cds3PlcpBip8ESCurrent,
       "cds3PlcpBip8ES24HrBucket": cds3PlcpBip8ES24HrBucket,
       "cds3PlcpBip8SESCurrent": cds3PlcpBip8SESCurrent,
       "cds3PlcpBip8SES24HrBucket": cds3PlcpBip8SES24HrBucket,
       "cds3PlcpSEFSCurrent": cds3PlcpSEFSCurrent,
       "cds3PlcpSEFS24HrBucket": cds3PlcpSEFS24HrBucket,
       "cds3PlcpUASCurrent": cds3PlcpUASCurrent,
       "cds3PlcpUAS24HrBucket": cds3PlcpUAS24HrBucket,
       "cds3Stats": cds3Stats,
       "cds3StatsTable": cds3StatsTable,
       "cds3StatsEntry": cds3StatsEntry,
       "cds3RcvLOSCount": cds3RcvLOSCount,
       "cds3RcvOOFCount": cds3RcvOOFCount,
       "cds3RAICount": cds3RAICount,
       "cds3CCVCount": cds3CCVCount,
       "cds3FECount": cds3FECount,
       "cds3EXZSCount": cds3EXZSCount,
       "cds3LCVCount": cds3LCVCount,
       "cds3PCVCount": cds3PCVCount,
       "cds3CPECount": cds3CPECount,
       "cds3FEBECount": cds3FEBECount,
       "cds3RcvAISCount": cds3RcvAISCount,
       "cds3PlcpStatsTable": cds3PlcpStatsTable,
       "cds3PlcpStatsEntry": cds3PlcpStatsEntry,
       "cds3PlcpRcvBip8Count": cds3PlcpRcvBip8Count,
       "cds3PlcpRcvOOFCount": cds3PlcpRcvOOFCount,
       "cds3PlcpRcvRAICount": cds3PlcpRcvRAICount,
       "cds3PlcpFECount": cds3PlcpFECount,
       "cds3PlcpFESecCount": cds3PlcpFESecCount,
       "cds3PlcpSEFSecCount": cds3PlcpSEFSecCount,
       "cds3PlcpFEBECount": cds3PlcpFEBECount,
       "cds3PlcpFEBESecCount": cds3PlcpFEBESecCount,
       "cds3PlcpSEFEBESecCount": cds3PlcpSEFEBESecCount,
       "cds3IntervalTable": cds3IntervalTable,
       "cds3IntervalEntry": cds3IntervalEntry,
       "cds3IntervalNumber": cds3IntervalNumber,
       "cds3IntervalLSESs": cds3IntervalLSESs,
       "cds3Current24HrTable": cds3Current24HrTable,
       "cds3Current24HrEntry": cds3Current24HrEntry,
       "cds3LCVCurrent24Hr": cds3LCVCurrent24Hr,
       "cds3LESCurrent24Hr": cds3LESCurrent24Hr,
       "cds3PCVCurrent24Hr": cds3PCVCurrent24Hr,
       "cds3PESCurrent24Hr": cds3PESCurrent24Hr,
       "cds3PSESCurrent24Hr": cds3PSESCurrent24Hr,
       "cds3SEFSCurrent24Hr": cds3SEFSCurrent24Hr,
       "cds3UASCurrent24Hr": cds3UASCurrent24Hr,
       "cds3CCVCurrent24Hr": cds3CCVCurrent24Hr,
       "cds3CESCurrent24Hr": cds3CESCurrent24Hr,
       "cds3CSESCurrent24Hr": cds3CSESCurrent24Hr,
       "cds3LSESCurrent24Hr": cds3LSESCurrent24Hr,
       "cds3Previous24HrTable": cds3Previous24HrTable,
       "cds3Previous24HrEntry": cds3Previous24HrEntry,
       "cds3LCVPrevious24Hr": cds3LCVPrevious24Hr,
       "cds3LESPrevious24Hr": cds3LESPrevious24Hr,
       "cds3PCVPrevious24Hr": cds3PCVPrevious24Hr,
       "cds3PESPrevious24Hr": cds3PESPrevious24Hr,
       "cds3PSESPrevious24Hr": cds3PSESPrevious24Hr,
       "cds3SEFSPrevious24Hr": cds3SEFSPrevious24Hr,
       "cds3UASPrevious24Hr": cds3UASPrevious24Hr,
       "cds3CCVPrevious24Hr": cds3CCVPrevious24Hr,
       "cds3CESPrevious24Hr": cds3CESPrevious24Hr,
       "cds3CSESPrevious24Hr": cds3CSESPrevious24Hr,
       "cds3LSESPrevious24Hr": cds3LSESPrevious24Hr,
       "ciscoDs3MIBConformance": ciscoDs3MIBConformance,
       "ciscoDs3MIBCompliances": ciscoDs3MIBCompliances,
       "ciscoDs3MIBCompliance": ciscoDs3MIBCompliance,
       "ciscoDs3MIBGroups": ciscoDs3MIBGroups,
       "ciscoDs3ConfMIBGroup": ciscoDs3ConfMIBGroup,
       "cds3StatsMIBGroup": cds3StatsMIBGroup,
       "ciscoDs3AlarmMIBGroup": ciscoDs3AlarmMIBGroup,
       "ciscoPlcpCounterMIBGroup": ciscoPlcpCounterMIBGroup,
       "ciscoPlcpAlarmMIBGroup": ciscoPlcpAlarmMIBGroup,
       "ciscoDs3Previous24HrGroup": ciscoDs3Previous24HrGroup}
)
