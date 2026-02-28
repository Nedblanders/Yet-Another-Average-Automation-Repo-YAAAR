# SNMP MIB module (CISCO-SONET-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SONET-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:05:02 2026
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
 ifDescr,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
    "ifDescr",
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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")

(sonetLineCurrentStatus,
 sonetPathCurrentEntry,
 sonetPathCurrentStatus,
 sonetSectionCurrentStatus,
 sonetVTCurrentStatus) = mibBuilder.importSymbols(
    "SONET-MIB",
    "sonetLineCurrentStatus",
    "sonetPathCurrentEntry",
    "sonetPathCurrentStatus",
    "sonetSectionCurrentStatus",
    "sonetVTCurrentStatus")


# MODULE-IDENTITY

ciscoSonetMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 126)
)
if mibBuilder.loadTexts:
    ciscoSonetMIB.setRevisions(
        ("2003-03-07 00:00",
         "2002-06-14 00:00",
         "2002-05-22 00:00",
         "2001-10-17 00:00",
         "2000-07-12 00:00",
         "1999-03-08 00:00")
    )
if mibBuilder.loadTexts:
    ciscoSonetMIB.setLastUpdated("200303070000Z")
if mibBuilder.loadTexts:
    ciscoSonetMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSonetMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoSonetMIB.setDescription("The MIB module to describe SONET/SDH interfaces objects. This is an extension to the standard SONET MIB(RFC 2558).")


# Types definitions


# TEXTUAL-CONVENTIONS



class CsApsLineFailureCode(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("csApsChannelMismatch", 1),
          ("csApsProtectionByteFail", 2),
          ("csApsFEProtectionFailure", 3),
          ("csApsModeMismatch", 4))
    )

    if mibBuilder.loadTexts:
        description = "The Sonet APS line failure code - this is the failure encountered by the APS line. csApsChannelMismatch: Transmitted K1 byte and received K2 byte do not match. csApsProtectionByteFail: It could mean either K1 byte with invalid type of switch request bits was received, or, priority of received K1 byte is lower than the transmitted K1 byte. csApsFEProtectionFailure: Remote end error detected. csApsModeMismatch: APS architecture mode mismatch."


class CsApsLineFailureStatus(TextualConvention, Bits):
    status = "current"
    namedValues = NamedValues(
        *(("noApsLineFailure", 0),
          ("csApsChannelMismatchBit", 1),
          ("csApsProtectionByteFailBit", 2),
          ("csApsFEProtectionFailureBit", 3),
          ("csApsModeMismatchBit", 4))
    )
    if mibBuilder.loadTexts:
        description = "The indication of the APS line failure status with a bit map representing multiple failures. noApsLineFailure bit indicates current failure status. This bit should be set ONLY if no other bit is set. csApsChannelMismatchBit is set when the APS line is in csApsChannelMismatch. csApsProtectionByteFailBit is set when the APS line is in csApsProtectionByteFail failure code. csApsFEProtectionFailureBit is set when the APS line is in csApsFEProtectionFailure. csApsModeMismatchBit is set when the APS line is in csApsModeMismatch."


class CsApsLineSwitchReason(TextualConvention, Integer32):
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
              10)
        )
    )
    namedValues = NamedValues(
        *(("csApsOther", 1),
          ("csApsRevertive", 2),
          ("csApsManual", 3),
          ("csApsSignalDefectLow", 4),
          ("csApsSignalDefectHigh", 5),
          ("csApsSignalFailureLow", 6),
          ("csApsSignalFailureHigh", 7),
          ("csApsForceSwitch", 8),
          ("csApsLockOut", 9),
          ("csApsNoSwitch", 10))
    )

    if mibBuilder.loadTexts:
        description = "The reason why APS switch happened. When the working line on one end fails, its other end is told to do an APS switch. The following options in the increasing order of priority indicate what type of switch request it is. csApsRevertive : Switch back to working line after the Wait-to-Restore interval is over, and failures are cleared. It is the lowest priority. csApsManual : Manual switch causes APS switch unless a request of equal or higher priority is in effect. csApsSignalDefectLow : Switch happened because threshold for 'csApsSigFaultBER' was exceeded. csApsSignalDefectHigh : Same as above, but higher priority. csApsSignalFailureLow : Switch happened because threshold for 'csApsSigDegradeBER' was exceeded. csApsSignalFailureHigh : Same as above, but higher priority. csApsForceSwitch : Forced switch forces hardware to switch the active line even if the other line (could be working line or protection line) is in alarm. csApsLockOut : This is the highest priority switch. This will override all other requests. csApsNoSwitch : This is a state when no switch happens."


# MIB Managed Objects in the order of their OIDs

_CiscoSonetMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoSonetMIBNotifs = _CiscoSonetMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 0)
)
_CiscoSonetMIBObjects_ObjectIdentity = ObjectIdentity
ciscoSonetMIBObjects = _CiscoSonetMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1)
)
_CsConfig_ObjectIdentity = ObjectIdentity
csConfig = _CsConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 1)
)
_CsConfigTable_Object = MibTable
csConfigTable = _CsConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 1, 1)
)
if mibBuilder.loadTexts:
    csConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    csConfigTable.setDescription("The SONET/SDH configuration table. This table has objects for configuring sonet lines.")
_CsConfigEntry_Object = MibTableRow
csConfigEntry = _CsConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 1, 1, 1)
)
csConfigEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    csConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    csConfigEntry.setDescription("An entry in the table. There is an entry for each SONET line in the table. Entries are automatically created for an ifType value of sonet(39). 'ifAdminStatus' from the ifTable must be used to enable or disable a line. A line is in disabled(down) state unless provisioned 'up' using 'ifAdminStatus'.")


class _CsConfigLoopbackType_Type(Integer32):
    """Custom type csConfigLoopbackType based on Integer32"""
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
        *(("noLoopback", 1),
          ("lineLocal", 2),
          ("lineRemote", 3))
    )


_CsConfigLoopbackType_Type.__name__ = "Integer32"
_CsConfigLoopbackType_Object = MibTableColumn
csConfigLoopbackType = _CsConfigLoopbackType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 1, 1, 1, 1),
    _CsConfigLoopbackType_Type()
)
csConfigLoopbackType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csConfigLoopbackType.setStatus("current")
if mibBuilder.loadTexts:
    csConfigLoopbackType.setDescription("This object specifies the desired loopback mode configuration of the SONET line. The possible values of this objects are follows: noLoopback : Not in the loopback state. lineLocal : The signal transmitted from this interface is connected to the associated incoming receiver. This ensures that the SONET frame transmitted from the interface is received back at the interface. lineRemote : The signal received at the interface is looped back out to the associated transmitter. This ensures that the remote equipment that originated the signal receives it back. The signal may undergo degradation as a result of the characteristics of the transmission medium.")


class _CsConfigXmtClockSource_Type(Integer32):
    """Custom type csConfigXmtClockSource based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("loopTiming", 1),
          ("localTiming", 2))
    )


_CsConfigXmtClockSource_Type.__name__ = "Integer32"
_CsConfigXmtClockSource_Object = MibTableColumn
csConfigXmtClockSource = _CsConfigXmtClockSource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 1, 1, 1, 2),
    _CsConfigXmtClockSource_Type()
)
csConfigXmtClockSource.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csConfigXmtClockSource.setStatus("current")
if mibBuilder.loadTexts:
    csConfigXmtClockSource.setDescription("Specifies the source of the transmit clock. loopTiming: indicates that the recovered receive clock is used as the transmit clock. localTiming: indicates that a local clock source is used or that an external clock is attached to the box containing the interface. ")


class _CsConfigFrameScramble_Type(Integer32):
    """Custom type csConfigFrameScramble based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("disabled", 1),
          ("enabled", 2))
    )


_CsConfigFrameScramble_Type.__name__ = "Integer32"
_CsConfigFrameScramble_Object = MibTableColumn
csConfigFrameScramble = _CsConfigFrameScramble_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 1, 1, 1, 3),
    _CsConfigFrameScramble_Type()
)
csConfigFrameScramble.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csConfigFrameScramble.setStatus("current")
if mibBuilder.loadTexts:
    csConfigFrameScramble.setReference("GR-253-CORE Issue 3, September 2000: Section 5.1.3.")
if mibBuilder.loadTexts:
    csConfigFrameScramble.setDescription("This object is used to disable or enable the Scrambling option in SONET line.")


class _CsConfigType_Type(Integer32):
    """Custom type csConfigType based on Integer32"""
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
              9)
        )
    )
    namedValues = NamedValues(
        *(("sonetSts3c", 1),
          ("sonetStm1", 2),
          ("sonetSts12c", 3),
          ("sonetStm4", 4),
          ("sonetSts48c", 5),
          ("sonetStm16", 6),
          ("sonetSts192c", 7),
          ("sonetStm64", 8),
          ("sonetSts3", 9))
    )


_CsConfigType_Type.__name__ = "Integer32"
_CsConfigType_Object = MibTableColumn
csConfigType = _CsConfigType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 1, 1, 1, 4),
    _CsConfigType_Type()
)
csConfigType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csConfigType.setStatus("current")
if mibBuilder.loadTexts:
    csConfigType.setDescription("This object represents the configured line type. Sts is SONET format. Stm is SDH format. sonetSts3c : OC3 concatenated sonetStm1 : European standard OC3 sonetSts12c : OC12 concatenated sonetStm4 : European standard OC12 sonetSts48c : OC48 concatenated sonetStm16 : European standard OC48 sonetSts192c : OC-192 concatenated sonetStm64 : European standard OC-192 sonetSts3 : OC3 (unconcatenated) ")


class _CsConfigRDIVType_Type(Integer32):
    """Custom type csConfigRDIVType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              3)
        )
    )
    namedValues = NamedValues(
        *(("onebit", 1),
          ("threebit", 3))
    )


_CsConfigRDIVType_Type.__name__ = "Integer32"
_CsConfigRDIVType_Object = MibTableColumn
csConfigRDIVType = _CsConfigRDIVType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 1, 1, 1, 5),
    _CsConfigRDIVType_Type()
)
csConfigRDIVType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csConfigRDIVType.setStatus("current")
if mibBuilder.loadTexts:
    csConfigRDIVType.setDescription("This object specifies the type of RDI-V (Remote Defect Indication - Virtual Tributary/Container) sent by this Network Element (NE) to the remote Network Element. onebit : use 1 bit RDI-V threebit : use 3 bit enhanced RDI-V. Default is onebit.")


class _CsConfigRDIPType_Type(Integer32):
    """Custom type csConfigRDIPType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              3)
        )
    )
    namedValues = NamedValues(
        *(("onebit", 1),
          ("threebit", 3))
    )


_CsConfigRDIPType_Type.__name__ = "Integer32"
_CsConfigRDIPType_Object = MibTableColumn
csConfigRDIPType = _CsConfigRDIPType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 1, 1, 1, 6),
    _CsConfigRDIPType_Type()
)
csConfigRDIPType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csConfigRDIPType.setStatus("current")
if mibBuilder.loadTexts:
    csConfigRDIPType.setDescription("This object represents the type of RDI-P (Remote Defect Indication - Path) sent by this Network Element (NE) to remote Network Element. onebit : use 1 bit RDI-P threebit : use 3 bit enhanced RDI-P. Default is onebit.")
_CsVTConfigTable_Object = MibTable
csVTConfigTable = _CsVTConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 1, 2)
)
if mibBuilder.loadTexts:
    csVTConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    csVTConfigTable.setDescription("This table contains objects to configure the VT/VC (Virtual Tributary / Virtual Container) related properties of SONET/SDH lines.")
_CsVTConfigEntry_Object = MibTableRow
csVTConfigEntry = _CsVTConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 1, 2, 1)
)
if mibBuilder.loadTexts:
    csVTConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    csVTConfigEntry.setDescription("There is an entry in this table for each SONET line that supports SONET virtual tributaries or SDH virtual containers. Each entry in this table will have a corresponding entry in csConfigTable.")


class _CsTributaryType_Type(Integer32):
    """Custom type csTributaryType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("vt15vc11", 1),
          ("vt2vc12", 2))
    )


_CsTributaryType_Type.__name__ = "Integer32"
_CsTributaryType_Object = MibTableColumn
csTributaryType = _CsTributaryType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 1, 2, 1, 1),
    _CsTributaryType_Type()
)
csTributaryType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csTributaryType.setStatus("current")
if mibBuilder.loadTexts:
    csTributaryType.setDescription("Type of the tributary carried within the SONET/SDH signal. vt15vc11 : carries T1 signal vt2vc12 : carries E1 signal ")


class _CsTributaryMappingType_Type(Integer32):
    """Custom type csTributaryMappingType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("asynchronous", 1),
          ("byteSynchronous", 2))
    )


_CsTributaryMappingType_Type.__name__ = "Integer32"
_CsTributaryMappingType_Object = MibTableColumn
csTributaryMappingType = _CsTributaryMappingType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 1, 2, 1, 2),
    _CsTributaryMappingType_Type()
)
csTributaryMappingType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csTributaryMappingType.setStatus("current")
if mibBuilder.loadTexts:
    csTributaryMappingType.setDescription("This object represents the VT/VC mapping type. asynchronous: In this mode, the channel structure of DS1/E1 is neither visible nor preserved. byteSynchronous: In this mode, the DS0 signals inside the VT/VC can be found and extracted from the frame. Default is asynchronous(1).")


class _CsTributaryFramingType_Type(Integer32):
    """Custom type csTributaryFramingType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("notApplicable", 1),
          ("dsx1D4", 2),
          ("dsx1ESF", 3))
    )


_CsTributaryFramingType_Type.__name__ = "Integer32"
_CsTributaryFramingType_Object = MibTableColumn
csTributaryFramingType = _CsTributaryFramingType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 1, 2, 1, 3),
    _CsTributaryFramingType_Type()
)
csTributaryFramingType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csTributaryFramingType.setStatus("current")
if mibBuilder.loadTexts:
    csTributaryFramingType.setDescription("This object represents the framing type to be assigned to the virtual tributaries in byte sync mapping mode. notApplicable : If VT mapping is not byteSynchronous(2). dsx1ESF : Extended Superframe Format dsx1D4 : Superframe Format Default is dsx1ESF(3) if csTributaryMappingType is byteSynchronous(2). For asynchronous(1) mapping, the default is notApplicable(1). The value notApplicable(1) can not be set.")


class _CsSignallingTransportMode_Type(Integer32):
    """Custom type csSignallingTransportMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("notApplicable", 1),
          ("signallingTransferMode", 2),
          ("clearMode", 3))
    )


_CsSignallingTransportMode_Type.__name__ = "Integer32"
_CsSignallingTransportMode_Object = MibTableColumn
csSignallingTransportMode = _CsSignallingTransportMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 1, 2, 1, 4),
    _CsSignallingTransportMode_Type()
)
csSignallingTransportMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csSignallingTransportMode.setStatus("current")
if mibBuilder.loadTexts:
    csSignallingTransportMode.setDescription("This object represents the mode used to transport DS0 signalling information for T1 byteSynchronous mapping (GR253). In signallingTransferMode(2), the robbed-bit signalling is transferred to the VT header. In clearMode(3), only the framing bit is transferred to the VT header. Default is signallingTransferMode(2) if csTributaryMappingType is byteSynchronous. For asynchronous mapping, it is notApplicable(1). The value notApplicable(1) can not be set.")


class _CsTributaryGroupingType_Type(Integer32):
    """Custom type csTributaryGroupingType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("notApplicable", 1),
          ("au3Grouping", 2),
          ("au4Grouping", 3))
    )


_CsTributaryGroupingType_Type.__name__ = "Integer32"
_CsTributaryGroupingType_Object = MibTableColumn
csTributaryGroupingType = _CsTributaryGroupingType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 1, 2, 1, 5),
    _CsTributaryGroupingType_Type()
)
csTributaryGroupingType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csTributaryGroupingType.setStatus("current")
if mibBuilder.loadTexts:
    csTributaryGroupingType.setDescription("This object represents the method used to group VCs into an STM-1 signal. Applicable only to SDH. au3Grouping: STM1<-AU-3<-TUG-2<-TU-12<-VC12 or STM1<-AU-3<-TUG-2<-TU-11<-VC11. au4Grouping: STM1<-AU-4<-TUG-3<-TUG-2<-TU-12<-VC12 or STM1<-AU-4<-TUG-3<-TUG-2<-TU-11<-VC11. Default is au3Grouping(2) for SDH and notApplicable(1) for SONET.")
_CsApsConfig_ObjectIdentity = ObjectIdentity
csApsConfig = _CsApsConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 2)
)
_CsApsConfigTable_Object = MibTable
csApsConfigTable = _CsApsConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 2, 1)
)
if mibBuilder.loadTexts:
    csApsConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    csApsConfigTable.setDescription("This table contains objects to configure APS (Automatic Protection Switching) feature in a SONET Line. APS is the ability to configure a pair of SONET lines for redundancy so that the hardware will automatically switch the active line from working line to the protection line or vice versa, within 60ms, when the active line fails.")
_CsApsConfigEntry_Object = MibTableRow
csApsConfigEntry = _CsApsConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 2, 1, 1)
)
csApsConfigEntry.setIndexNames(
    (0, "CISCO-SONET-MIB", "csApsWorkingIndex"),
)
if mibBuilder.loadTexts:
    csApsConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    csApsConfigEntry.setDescription("An entry is created when an APS pair is configured. To create an entry, the following objects must be specified: csApsWorkingIndex, csApsProtectionIndex, csApsEnable, csApsArchMode. The protection line must not be active, i.e, ifAdminStatus must be 'down', while configuring APS. An entry is created by setting the value of 'csApsEnable' to csApsEnabled (2) and deleted by setting it to csApsDisabled (1). Once a line is configured as working line or protection line, it remains in that role until APS is disabled on that sonet line pair. It remains in the working/protection role even after the card is reset.")
_CsApsWorkingIndex_Type = InterfaceIndex
_CsApsWorkingIndex_Object = MibTableColumn
csApsWorkingIndex = _CsApsWorkingIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 2, 1, 1, 1),
    _CsApsWorkingIndex_Type()
)
csApsWorkingIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csApsWorkingIndex.setStatus("current")
if mibBuilder.loadTexts:
    csApsWorkingIndex.setReference("GR-253-CORE, G.783 AnnexB")
if mibBuilder.loadTexts:
    csApsWorkingIndex.setDescription("When a pair of APS lines is configured, one line has to be the working line, which is the primary line, and the other has to be the protection line, which is the backup line. This object refers to the working line in the APS pair. For G.783 AnnexB, this index refers to Working Section 1.")
_CsApsProtectionIndex_Type = InterfaceIndex
_CsApsProtectionIndex_Object = MibTableColumn
csApsProtectionIndex = _CsApsProtectionIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 2, 1, 1, 2),
    _CsApsProtectionIndex_Type()
)
csApsProtectionIndex.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csApsProtectionIndex.setStatus("current")
if mibBuilder.loadTexts:
    csApsProtectionIndex.setReference("GR-253-CORE, G.783 AnnexB")
if mibBuilder.loadTexts:
    csApsProtectionIndex.setDescription("The protection line indicates that it will become the active line when an APS switch occurs (APS switch could occur because of a failure on the working line). For G.783 AnnexB, This index refers to Working Section 2.")


class _CsApsEnable_Type(Integer32):
    """Custom type csApsEnable based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("csApsDisabled", 1),
          ("csApsEnabled", 2))
    )


_CsApsEnable_Type.__name__ = "Integer32"
_CsApsEnable_Object = MibTableColumn
csApsEnable = _CsApsEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 2, 1, 1, 3),
    _CsApsEnable_Type()
)
csApsEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csApsEnable.setStatus("current")
if mibBuilder.loadTexts:
    csApsEnable.setDescription("This object is used to enable or disable the APS feature on the working/protection line pairs. When enabled, the hardware will automatically switch the active line from the working line to the protection line within 60ms, or vice versa.")


class _CsApsArchMode_Type(Integer32):
    """Custom type csApsArchMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("onePlusOne", 1),
          ("oneToOne", 2),
          ("anexBOnePlusOne", 3),
          ("ycableOnePlusOneNok1k2", 4),
          ("straightOnePlusOneNok1k2", 5))
    )


_CsApsArchMode_Type.__name__ = "Integer32"
_CsApsArchMode_Object = MibTableColumn
csApsArchMode = _CsApsArchMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 2, 1, 1, 4),
    _CsApsArchMode_Type()
)
csApsArchMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csApsArchMode.setStatus("current")
if mibBuilder.loadTexts:
    csApsArchMode.setDescription("This object is used to configure APS architecture mode on the working/protection line pairs. All of the following are supported on single slot. oneToOne(2) is not supported across 2 slots,i.e. the working and protection slot numbers must be the same in oneToOne(2). onePlusOne : This can be supported on the same card and across 2 cards. This mode means that the transmit and receive signals go only over the active line(which could be working or protection line). (straight cable implied) oneToOne : This is supported only on the same card This mode means that the transmit and receive signals go over the working and protection lines. (straight cable implied) anexBOnePlusOne : This can be supported on the same card and across 2 cards. This mode is like the onePlusOne mode, except that the 'csApsDirection' can only be bi-directional. (straight cable implied) ycableOnePlusOneNok1k2: With Y-cable ignore K1K2 bytes. This mode is the Y-cable redundancy mode. straightOnePlusOneNok1k2 : With straight cable, ignore K1K2 bytes. This mode is like onePlusOne, but with K1, K2 bytes ignored.")


class _CsApsActiveLine_Type(Integer32):
    """Custom type csApsActiveLine based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("csApsWorkingLine", 1),
          ("csApsProtectionLine", 2),
          ("csApsNone", 3))
    )


_CsApsActiveLine_Type.__name__ = "Integer32"
_CsApsActiveLine_Object = MibTableColumn
csApsActiveLine = _CsApsActiveLine_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 2, 1, 1, 5),
    _CsApsActiveLine_Type()
)
csApsActiveLine.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csApsActiveLine.setStatus("current")
if mibBuilder.loadTexts:
    csApsActiveLine.setReference("GR-253-CORE, G.783 AnnexB")
if mibBuilder.loadTexts:
    csApsActiveLine.setDescription("This object indicates which line is currently active. It could be the working line(Section 1 for Annex B), the protection line(Section 2 for Annex B) or none if neither working nor protection line is active. This object reflects the status of receive direction.")


class _CsApsSigFaultBER_Type(Unsigned32):
    """Custom type csApsSigFaultBER based on Unsigned32"""
    defaultValue = 3

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(3, 5),
    )


_CsApsSigFaultBER_Type.__name__ = "Unsigned32"
_CsApsSigFaultBER_Object = MibTableColumn
csApsSigFaultBER = _CsApsSigFaultBER_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 2, 1, 1, 6),
    _CsApsSigFaultBER_Type()
)
csApsSigFaultBER.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csApsSigFaultBER.setStatus("current")
if mibBuilder.loadTexts:
    csApsSigFaultBER.setDescription("This object contains the Bit Error Rate threshold for Signal Fault detection on the working line. Once this threshold is exceeded, an APS switch will occur. This value is 10 to the -n, where n is between 3 and 5.")


class _CsApsSigDegradeBER_Type(Unsigned32):
    """Custom type csApsSigDegradeBER based on Unsigned32"""
    defaultValue = 5

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(5, 9),
    )


_CsApsSigDegradeBER_Type.__name__ = "Unsigned32"
_CsApsSigDegradeBER_Object = MibTableColumn
csApsSigDegradeBER = _CsApsSigDegradeBER_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 2, 1, 1, 7),
    _CsApsSigDegradeBER_Type()
)
csApsSigDegradeBER.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csApsSigDegradeBER.setStatus("current")
if mibBuilder.loadTexts:
    csApsSigDegradeBER.setDescription("This object contains the Bit Error Rate threshold for Signal Degrade detection on the working line. Once this threshold is exceeded, an APS switch will occur. This value is 10 to -n where n is between 5 and 9.")


class _CsApsWaitToRestore_Type(Unsigned32):
    """Custom type csApsWaitToRestore based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 12),
    )


_CsApsWaitToRestore_Type.__name__ = "Unsigned32"
_CsApsWaitToRestore_Object = MibTableColumn
csApsWaitToRestore = _CsApsWaitToRestore_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 2, 1, 1, 8),
    _CsApsWaitToRestore_Type()
)
csApsWaitToRestore.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csApsWaitToRestore.setStatus("current")
if mibBuilder.loadTexts:
    csApsWaitToRestore.setUnits("minutes")
if mibBuilder.loadTexts:
    csApsWaitToRestore.setDescription("This object contains interval in minutes to wait before attempting to switch back to working line. Not applicable if the line is configured in non-revertive mode, i.e. protection line will continue to be active, even if failures on the working line are cleared. The framer clears the signal-fault and signal-degrade when APS switch occurs. Please refer to 'csApsRevertive' for description of non-revertive.")


class _CsApsDirection_Type(Integer32):
    """Custom type csApsDirection based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("uniDirectional", 1),
          ("biDirectional", 2))
    )


_CsApsDirection_Type.__name__ = "Integer32"
_CsApsDirection_Object = MibTableColumn
csApsDirection = _CsApsDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 2, 1, 1, 9),
    _CsApsDirection_Type()
)
csApsDirection.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csApsDirection.setStatus("current")
if mibBuilder.loadTexts:
    csApsDirection.setDescription("This object is used to configure the switching direction which this APS line supports. Unidirectional : APS switch only in one direction. Bidirectional : APS switch in both ends of the line.")


class _CsApsRevertive_Type(Integer32):
    """Custom type csApsRevertive based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("nonrevertive", 1),
          ("revertive", 2))
    )


_CsApsRevertive_Type.__name__ = "Integer32"
_CsApsRevertive_Object = MibTableColumn
csApsRevertive = _CsApsRevertive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 2, 1, 1, 10),
    _CsApsRevertive_Type()
)
csApsRevertive.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csApsRevertive.setStatus("current")
if mibBuilder.loadTexts:
    csApsRevertive.setDescription("This object is used to configure the APS revertive or nonrevertive option. revertive : Will switch the working line back to active state after the Wait-To-restore interval has expired and the working line Signal-Fault/Signal-Degrade has been cleared. Please refer to 'csApsWaitToRestore' for description of Wait-To-Restore interval. nonrevertive : The protection line continues to be the active line, The active line does not switch to the working line.")


class _CsApsDirectionOperational_Type(Integer32):
    """Custom type csApsDirectionOperational based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("uniDirectional", 1),
          ("biDirectional", 2))
    )


_CsApsDirectionOperational_Type.__name__ = "Integer32"
_CsApsDirectionOperational_Object = MibTableColumn
csApsDirectionOperational = _CsApsDirectionOperational_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 2, 1, 1, 11),
    _CsApsDirectionOperational_Type()
)
csApsDirectionOperational.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csApsDirectionOperational.setStatus("current")
if mibBuilder.loadTexts:
    csApsDirectionOperational.setDescription("This object shows the actual APS direction that is implemented on the Near End terminal. APS direction configured through csApsDirection is negotiated with the Far End and APS direction setting acceptable to both ends is operational at the Near End.")


class _CsApsArchModeOperational_Type(Integer32):
    """Custom type csApsArchModeOperational based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("onePlusOne", 1),
          ("oneToOne", 2),
          ("anexBOnePlusOne", 3),
          ("ycableOnePlusOneNok1k2", 4),
          ("straightOnePlusOneNok1k2", 5))
    )


_CsApsArchModeOperational_Type.__name__ = "Integer32"
_CsApsArchModeOperational_Object = MibTableColumn
csApsArchModeOperational = _CsApsArchModeOperational_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 2, 1, 1, 12),
    _CsApsArchModeOperational_Type()
)
csApsArchModeOperational.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csApsArchModeOperational.setStatus("current")
if mibBuilder.loadTexts:
    csApsArchModeOperational.setDescription("This object shows the actual APS architecture mode that is implemented on the Near End terminal. APS architecture mode configured through csApsArchMode object is negotiated with the Far End through APS channel. Architecture mode acceptable to both the Near End and the Far End terminals is then operational at the Near End. This value can be different than the APS Architecture mode configured.")


class _CsApsChannelProtocol_Type(Integer32):
    """Custom type csApsChannelProtocol based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("bellcore", 1),
          ("itu", 2))
    )


_CsApsChannelProtocol_Type.__name__ = "Integer32"
_CsApsChannelProtocol_Object = MibTableColumn
csApsChannelProtocol = _CsApsChannelProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 2, 1, 1, 13),
    _CsApsChannelProtocol_Type()
)
csApsChannelProtocol.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csApsChannelProtocol.setStatus("current")
if mibBuilder.loadTexts:
    csApsChannelProtocol.setReference("GR-253-CORE, G.783")
if mibBuilder.loadTexts:
    csApsChannelProtocol.setDescription("This object allows to configure APS channel protocol to be implemented at Near End terminal. K1 and K2 overhead bytes in a SONET signal are used as an APS channel. This channel is used to carry APS protocol. Possible values: bellcore(1) : Implements APS channel protocol as defined in bellcore document GR-253-CORE. itu(2) : Implements APS channel protocol as defined in ITU document G.783.")
_CsApsFailureStatus_Type = CsApsLineFailureStatus
_CsApsFailureStatus_Object = MibTableColumn
csApsFailureStatus = _CsApsFailureStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 2, 1, 1, 14),
    _CsApsFailureStatus_Type()
)
csApsFailureStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csApsFailureStatus.setStatus("current")
if mibBuilder.loadTexts:
    csApsFailureStatus.setReference("GR-253-CORE, G.783")
if mibBuilder.loadTexts:
    csApsFailureStatus.setDescription("This object indicates APS line failure status.")
_CsApsSwitchReason_Type = CsApsLineSwitchReason
_CsApsSwitchReason_Object = MibTableColumn
csApsSwitchReason = _CsApsSwitchReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 2, 1, 1, 15),
    _CsApsSwitchReason_Type()
)
csApsSwitchReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csApsSwitchReason.setStatus("current")
if mibBuilder.loadTexts:
    csApsSwitchReason.setReference("GR-253-CORE, G.783")
if mibBuilder.loadTexts:
    csApsSwitchReason.setDescription("This object indicates APS line switch reason.")


class _CsApsPrimarySection_Type(Integer32):
    """Custom type csApsPrimarySection based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("workingSection1", 1),
          ("workingSection2", 2),
          ("none", 3))
    )


_CsApsPrimarySection_Type.__name__ = "Integer32"
_CsApsPrimarySection_Object = MibTableColumn
csApsPrimarySection = _CsApsPrimarySection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 2, 1, 1, 16),
    _CsApsPrimarySection_Type()
)
csApsPrimarySection.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csApsPrimarySection.setStatus("current")
if mibBuilder.loadTexts:
    csApsPrimarySection.setReference("G.783 AnnexB")
if mibBuilder.loadTexts:
    csApsPrimarySection.setDescription("This object indicates which working section is the APS primary section. In G.783 AnnexB, the K1/K2 Bytes are received on the secondary Section. All the Switch Requests are for a switch from the primary section to the secondary section. The object csApsActiveline will indicate which section is currently carrying the traffic. Once the switch request clears normally, traffic is maintained on the section to which it was switched by making that section the primary section. Possible values: workingSection1(1): Working Section 1 is Primary Section workingSection2(2): Working Section 2 is Primary Section none(3) : none.")
_CsApsLineFailureCode_Type = CsApsLineFailureCode
_CsApsLineFailureCode_Object = MibScalar
csApsLineFailureCode = _CsApsLineFailureCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 2, 2),
    _CsApsLineFailureCode_Type()
)
csApsLineFailureCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csApsLineFailureCode.setStatus("current")
if mibBuilder.loadTexts:
    csApsLineFailureCode.setReference("GR-253-CORE, G.783")
if mibBuilder.loadTexts:
    csApsLineFailureCode.setDescription("The object indicates the APS line failure code. This is the failure encountered by the APS line. Refer to CsApsLineFailureCode TC for failure code definitions. The object is used for notifications.")
_CsApsLineSwitchReason_Type = CsApsLineSwitchReason
_CsApsLineSwitchReason_Object = MibScalar
csApsLineSwitchReason = _CsApsLineSwitchReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 2, 3),
    _CsApsLineSwitchReason_Type()
)
csApsLineSwitchReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csApsLineSwitchReason.setStatus("current")
if mibBuilder.loadTexts:
    csApsLineSwitchReason.setDescription("This object indicates the APS line switch reason. When the working line on one end fails, its other end is told to do an APS switch. Refer to CsApsLineSwitchReason TC for more information. The object is used for notifications.")
_CsSection_ObjectIdentity = ObjectIdentity
csSection = _CsSection_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 3)
)
_CssTotalTable_Object = MibTable
cssTotalTable = _CssTotalTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cssTotalTable.setStatus("current")
if mibBuilder.loadTexts:
    cssTotalTable.setDescription("The SONET/SDH Section Total table. It contains the cumulative sum of the various statistics for the 24 hour period preceding the current interval. The object 'sonetMediumValidIntervals' from RFC2558 contains the number of 15 minute intervals that have elapsed since the line is enabled. ")
_CssTotalEntry_Object = MibTableRow
cssTotalEntry = _CssTotalEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 3, 1, 1)
)
cssTotalEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cssTotalEntry.setStatus("current")
if mibBuilder.loadTexts:
    cssTotalEntry.setDescription("An entry in the SONET/SDH Section Total table. Entries are created automatically for sonet lines.")
_CssTotalESs_Type = Gauge32
_CssTotalESs_Object = MibTableColumn
cssTotalESs = _CssTotalESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 3, 1, 1, 1),
    _CssTotalESs_Type()
)
cssTotalESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssTotalESs.setStatus("current")
if mibBuilder.loadTexts:
    cssTotalESs.setUnits("errored seconds")
if mibBuilder.loadTexts:
    cssTotalESs.setReference(" RFC2558 ")
if mibBuilder.loadTexts:
    cssTotalESs.setDescription("The number of Errored Seconds encountered by a SONET/SDH Section in the last 24 hours.")
_CssTotalSESs_Type = Gauge32
_CssTotalSESs_Object = MibTableColumn
cssTotalSESs = _CssTotalSESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 3, 1, 1, 2),
    _CssTotalSESs_Type()
)
cssTotalSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssTotalSESs.setStatus("current")
if mibBuilder.loadTexts:
    cssTotalSESs.setUnits("severely errored seconds")
if mibBuilder.loadTexts:
    cssTotalSESs.setReference(" RFC2558 ")
if mibBuilder.loadTexts:
    cssTotalSESs.setDescription("The number of Severely Errored Seconds encountered by a SONET/SDH Section in the last 24 hours.")
_CssTotalSEFSs_Type = Gauge32
_CssTotalSEFSs_Object = MibTableColumn
cssTotalSEFSs = _CssTotalSEFSs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 3, 1, 1, 3),
    _CssTotalSEFSs_Type()
)
cssTotalSEFSs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssTotalSEFSs.setStatus("current")
if mibBuilder.loadTexts:
    cssTotalSEFSs.setUnits("severely errored framing seconds")
if mibBuilder.loadTexts:
    cssTotalSEFSs.setReference(" RFC2558 ")
if mibBuilder.loadTexts:
    cssTotalSEFSs.setDescription("The number of Severely Errored Framing Seconds encountered by a SONET/SDH Section in the last 24 hours.")
_CssTotalCVs_Type = Gauge32
_CssTotalCVs_Object = MibTableColumn
cssTotalCVs = _CssTotalCVs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 3, 1, 1, 4),
    _CssTotalCVs_Type()
)
cssTotalCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssTotalCVs.setStatus("current")
if mibBuilder.loadTexts:
    cssTotalCVs.setUnits("coding violations")
if mibBuilder.loadTexts:
    cssTotalCVs.setReference(" RFC2558 ")
if mibBuilder.loadTexts:
    cssTotalCVs.setDescription("The number of Coding Violations encountered by a SONET/SDH Section in the last 24 hours.")
_CssTraceTable_Object = MibTable
cssTraceTable = _CssTraceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 3, 2)
)
if mibBuilder.loadTexts:
    cssTraceTable.setStatus("current")
if mibBuilder.loadTexts:
    cssTraceTable.setDescription("The SONET/SDH Section Trace table. This table contains objects for tracing the sonet section.")
_CssTraceEntry_Object = MibTableRow
cssTraceEntry = _CssTraceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 3, 2, 1)
)
cssTraceEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cssTraceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cssTraceEntry.setDescription("An entry in the trace table. Entries exist for active sonet lines. The objects in this table are used to verify continued connection between the two ends of the line.")


class _CssTraceToTransmit_Type(OctetString):
    """Custom type cssTraceToTransmit based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(64, 64),
    )


_CssTraceToTransmit_Type.__name__ = "OctetString"
_CssTraceToTransmit_Object = MibTableColumn
cssTraceToTransmit = _CssTraceToTransmit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 3, 2, 1, 1),
    _CssTraceToTransmit_Type()
)
cssTraceToTransmit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cssTraceToTransmit.setStatus("current")
if mibBuilder.loadTexts:
    cssTraceToTransmit.setReference("GR-253-CORE")
if mibBuilder.loadTexts:
    cssTraceToTransmit.setDescription("Sonet Section Trace To Transmit. This is string that is transmitted to perform Sonet section trace diagnostics. The trace string is repetitively transmited so that a trace receiving terminal can verify its continued connection to the intended transmitter. The default value is a zero-length string. Unless this object is set to a non-zero length string, tracing will not be performed.")


class _CssTraceToExpect_Type(OctetString):
    """Custom type cssTraceToExpect based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(64, 64),
    )


_CssTraceToExpect_Type.__name__ = "OctetString"
_CssTraceToExpect_Object = MibTableColumn
cssTraceToExpect = _CssTraceToExpect_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 3, 2, 1, 2),
    _CssTraceToExpect_Type()
)
cssTraceToExpect.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cssTraceToExpect.setStatus("current")
if mibBuilder.loadTexts:
    cssTraceToExpect.setReference("GR-253-CORE")
if mibBuilder.loadTexts:
    cssTraceToExpect.setDescription("Sonet Section Trace To Expect. The receiving terminal verifies if the incoming string matches this string. The value of 'cssTraceFailure' indicates whether a trace mismatch occurred. The default value is a zero-length string.")
_CssTraceFailure_Type = TruthValue
_CssTraceFailure_Object = MibTableColumn
cssTraceFailure = _CssTraceFailure_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 3, 2, 1, 3),
    _CssTraceFailure_Type()
)
cssTraceFailure.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssTraceFailure.setStatus("current")
if mibBuilder.loadTexts:
    cssTraceFailure.setReference("GR-253-CORE")
if mibBuilder.loadTexts:
    cssTraceFailure.setDescription("The value of this object is set to 'true' when Sonet Section received trace does not match the 'cssTraceToExpect'.")


class _CssTraceReceived_Type(OctetString):
    """Custom type cssTraceReceived based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(64, 64),
    )


_CssTraceReceived_Type.__name__ = "OctetString"
_CssTraceReceived_Object = MibTableColumn
cssTraceReceived = _CssTraceReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 3, 2, 1, 4),
    _CssTraceReceived_Type()
)
cssTraceReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssTraceReceived.setStatus("current")
if mibBuilder.loadTexts:
    cssTraceReceived.setReference("GR-253-CORE")
if mibBuilder.loadTexts:
    cssTraceReceived.setDescription("This object is used to view the Sonet Section Trace that is received by the receiving terminal.")
_CsLine_ObjectIdentity = ObjectIdentity
csLine = _CsLine_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 4)
)
_CslTotalTable_Object = MibTable
cslTotalTable = _CslTotalTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cslTotalTable.setStatus("current")
if mibBuilder.loadTexts:
    cslTotalTable.setDescription("The SONET/SDH Line Total table. It contains the cumulative sum of the various statistics for the 24 hour period preceding the current interval. The object 'sonetMediumValidIntervals' from RFC2558 contains the number of 15 minute intervals that have elapsed since the line is enabled.")
_CslTotalEntry_Object = MibTableRow
cslTotalEntry = _CslTotalEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 4, 1, 1)
)
cslTotalEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cslTotalEntry.setStatus("current")
if mibBuilder.loadTexts:
    cslTotalEntry.setDescription("An entry in the SONET/SDH Line Total table. Entries are created automatically for sonet lines.")
_CslTotalESs_Type = Gauge32
_CslTotalESs_Object = MibTableColumn
cslTotalESs = _CslTotalESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 4, 1, 1, 1),
    _CslTotalESs_Type()
)
cslTotalESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslTotalESs.setStatus("current")
if mibBuilder.loadTexts:
    cslTotalESs.setUnits("errored seconds")
if mibBuilder.loadTexts:
    cslTotalESs.setDescription("The number of Errored Seconds encountered by a SONET/SDH Line in the last 24 hours.")
_CslTotalSESs_Type = Gauge32
_CslTotalSESs_Object = MibTableColumn
cslTotalSESs = _CslTotalSESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 4, 1, 1, 2),
    _CslTotalSESs_Type()
)
cslTotalSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslTotalSESs.setStatus("current")
if mibBuilder.loadTexts:
    cslTotalSESs.setUnits("severely errored seconds")
if mibBuilder.loadTexts:
    cslTotalSESs.setReference(" RFC2558 ")
if mibBuilder.loadTexts:
    cslTotalSESs.setDescription("The number of Severely Errored Seconds encountered by a SONET/SDH Line in the last 24 hours.")
_CslTotalCVs_Type = Gauge32
_CslTotalCVs_Object = MibTableColumn
cslTotalCVs = _CslTotalCVs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 4, 1, 1, 3),
    _CslTotalCVs_Type()
)
cslTotalCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslTotalCVs.setStatus("current")
if mibBuilder.loadTexts:
    cslTotalCVs.setUnits("coding violations")
if mibBuilder.loadTexts:
    cslTotalCVs.setReference(" RFC2558 ")
if mibBuilder.loadTexts:
    cslTotalCVs.setDescription("The number of Coding Violations encountered by a SONET/SDH Line in the last 24 hours.")
_CslTotalUASs_Type = Gauge32
_CslTotalUASs_Object = MibTableColumn
cslTotalUASs = _CslTotalUASs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 4, 1, 1, 4),
    _CslTotalUASs_Type()
)
cslTotalUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslTotalUASs.setStatus("current")
if mibBuilder.loadTexts:
    cslTotalUASs.setUnits("unavailable seconds")
if mibBuilder.loadTexts:
    cslTotalUASs.setReference(" RFC2558 ")
if mibBuilder.loadTexts:
    cslTotalUASs.setDescription("The number of Unavailable Seconds encountered by a SONET/SDH Line in the last 24 hours.")
_CslFarEndTotalTable_Object = MibTable
cslFarEndTotalTable = _CslFarEndTotalTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 4, 2)
)
if mibBuilder.loadTexts:
    cslFarEndTotalTable.setStatus("current")
if mibBuilder.loadTexts:
    cslFarEndTotalTable.setDescription("The SONET/SDH Far End Line Total table. It contains the cumulative sum of the various statistics for the 24 hour period preceding the current interval. The object 'sonetMediumValidIntervals' from RFC2558 contains the number of 15 minute intervals that have elapsed since the line is enabled.")
_CslFarEndTotalEntry_Object = MibTableRow
cslFarEndTotalEntry = _CslFarEndTotalEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 4, 2, 1)
)
cslFarEndTotalEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cslFarEndTotalEntry.setStatus("current")
if mibBuilder.loadTexts:
    cslFarEndTotalEntry.setDescription("An entry in the SONET/SDH Far End Line Total table. Entries are created automatically for sonet lines.")
_CslFarEndTotalESs_Type = Gauge32
_CslFarEndTotalESs_Object = MibTableColumn
cslFarEndTotalESs = _CslFarEndTotalESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 4, 2, 1, 1),
    _CslFarEndTotalESs_Type()
)
cslFarEndTotalESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslFarEndTotalESs.setStatus("current")
if mibBuilder.loadTexts:
    cslFarEndTotalESs.setUnits("errored seconds")
if mibBuilder.loadTexts:
    cslFarEndTotalESs.setReference(" RFC2558 ")
if mibBuilder.loadTexts:
    cslFarEndTotalESs.setDescription("The number of Errored Seconds encountered by a SONET/SDH Far End Line in the last 24 hours.")
_CslFarEndTotalSESs_Type = Gauge32
_CslFarEndTotalSESs_Object = MibTableColumn
cslFarEndTotalSESs = _CslFarEndTotalSESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 4, 2, 1, 2),
    _CslFarEndTotalSESs_Type()
)
cslFarEndTotalSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslFarEndTotalSESs.setStatus("current")
if mibBuilder.loadTexts:
    cslFarEndTotalSESs.setUnits("severely errored seconds")
if mibBuilder.loadTexts:
    cslFarEndTotalSESs.setReference(" RFC2558 ")
if mibBuilder.loadTexts:
    cslFarEndTotalSESs.setDescription("The number of Severely Errored Seconds encountered by a SONET/SDH Far End Line in the last 24 hours.")
_CslFarEndTotalCVs_Type = Gauge32
_CslFarEndTotalCVs_Object = MibTableColumn
cslFarEndTotalCVs = _CslFarEndTotalCVs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 4, 2, 1, 3),
    _CslFarEndTotalCVs_Type()
)
cslFarEndTotalCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslFarEndTotalCVs.setStatus("current")
if mibBuilder.loadTexts:
    cslFarEndTotalCVs.setUnits("coding violations")
if mibBuilder.loadTexts:
    cslFarEndTotalCVs.setReference(" RFC2558 ")
if mibBuilder.loadTexts:
    cslFarEndTotalCVs.setDescription("The number of Coding Violations encountered by a SONET/SDH Far End Line in the last 24 hours.")
_CslFarEndTotalUASs_Type = Gauge32
_CslFarEndTotalUASs_Object = MibTableColumn
cslFarEndTotalUASs = _CslFarEndTotalUASs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 4, 2, 1, 4),
    _CslFarEndTotalUASs_Type()
)
cslFarEndTotalUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslFarEndTotalUASs.setStatus("current")
if mibBuilder.loadTexts:
    cslFarEndTotalUASs.setUnits("unavailable seconds")
if mibBuilder.loadTexts:
    cslFarEndTotalUASs.setReference(" RFC2558 ")
if mibBuilder.loadTexts:
    cslFarEndTotalUASs.setDescription("The number of Unavailable Seconds encountered by a SONET/SDH Far End Line in the last 24 hours.")
_CsPath_ObjectIdentity = ObjectIdentity
csPath = _CsPath_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 5)
)
_CspTotalTable_Object = MibTable
cspTotalTable = _CspTotalTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 5, 1)
)
if mibBuilder.loadTexts:
    cspTotalTable.setStatus("current")
if mibBuilder.loadTexts:
    cspTotalTable.setDescription("The SONET/SDH Path Total table. It contains the cumulative sum of the various statistics for the 24 hour period preceding the current interval.The object 'sonetMediumValidIntervals' from RFC2558 contains the number of 15 minute intervals that have elapsed since the line is enabled.")
_CspTotalEntry_Object = MibTableRow
cspTotalEntry = _CspTotalEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 5, 1, 1)
)
cspTotalEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cspTotalEntry.setStatus("current")
if mibBuilder.loadTexts:
    cspTotalEntry.setDescription("An entry in the SONET/SDH Path Total table. Entries are created automatically for sonet lines.")
_CspTotalESs_Type = Gauge32
_CspTotalESs_Object = MibTableColumn
cspTotalESs = _CspTotalESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 5, 1, 1, 1),
    _CspTotalESs_Type()
)
cspTotalESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cspTotalESs.setStatus("current")
if mibBuilder.loadTexts:
    cspTotalESs.setUnits("errored seconds")
if mibBuilder.loadTexts:
    cspTotalESs.setReference(" RFC2558 ")
if mibBuilder.loadTexts:
    cspTotalESs.setDescription("The number of Errored Seconds encountered by a SONET/SDH Path in the last 24 hours.")
_CspTotalSESs_Type = Gauge32
_CspTotalSESs_Object = MibTableColumn
cspTotalSESs = _CspTotalSESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 5, 1, 1, 2),
    _CspTotalSESs_Type()
)
cspTotalSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cspTotalSESs.setStatus("current")
if mibBuilder.loadTexts:
    cspTotalSESs.setUnits("severely errored seconds")
if mibBuilder.loadTexts:
    cspTotalSESs.setReference(" RFC2558 ")
if mibBuilder.loadTexts:
    cspTotalSESs.setDescription("The number of Severely Errored Seconds encountered by a SONET/SDH Path in the last 24 hours.")
_CspTotalCVs_Type = Gauge32
_CspTotalCVs_Object = MibTableColumn
cspTotalCVs = _CspTotalCVs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 5, 1, 1, 3),
    _CspTotalCVs_Type()
)
cspTotalCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cspTotalCVs.setStatus("current")
if mibBuilder.loadTexts:
    cspTotalCVs.setUnits("coding violations")
if mibBuilder.loadTexts:
    cspTotalCVs.setReference(" RFC2558 ")
if mibBuilder.loadTexts:
    cspTotalCVs.setDescription("The number of Coding Violations encountered by a SONET/SDH Path in the last 24 hours.")
_CspTotalUASs_Type = Gauge32
_CspTotalUASs_Object = MibTableColumn
cspTotalUASs = _CspTotalUASs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 5, 1, 1, 4),
    _CspTotalUASs_Type()
)
cspTotalUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cspTotalUASs.setStatus("current")
if mibBuilder.loadTexts:
    cspTotalUASs.setUnits("unavailable seconds")
if mibBuilder.loadTexts:
    cspTotalUASs.setReference(" RFC2558 ")
if mibBuilder.loadTexts:
    cspTotalUASs.setDescription("The number of Unavailable Seconds encountered by a SONET/SDH Path in the last 24 hours.")
_CspFarEndTotalTable_Object = MibTable
cspFarEndTotalTable = _CspFarEndTotalTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 5, 2)
)
if mibBuilder.loadTexts:
    cspFarEndTotalTable.setStatus("current")
if mibBuilder.loadTexts:
    cspFarEndTotalTable.setDescription("The SONET/SDH Far End Path Total table. Far End is the remote end of the line. The table contains the cumulative sum of the various statistics for the 24 hour period preceding the current interval. The object 'sonetMediumValidIntervals' from RFC2558 contains the number of 15 minute intervals that have elapsed since the line is enabled. ")
_CspFarEndTotalEntry_Object = MibTableRow
cspFarEndTotalEntry = _CspFarEndTotalEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 5, 2, 1)
)
cspFarEndTotalEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cspFarEndTotalEntry.setStatus("current")
if mibBuilder.loadTexts:
    cspFarEndTotalEntry.setDescription("An entry in the SONET/SDH Far End Path Total table. Entries are created automatically for sonet lines.")
_CspFarEndTotalESs_Type = Gauge32
_CspFarEndTotalESs_Object = MibTableColumn
cspFarEndTotalESs = _CspFarEndTotalESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 5, 2, 1, 1),
    _CspFarEndTotalESs_Type()
)
cspFarEndTotalESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cspFarEndTotalESs.setStatus("current")
if mibBuilder.loadTexts:
    cspFarEndTotalESs.setUnits("errored seconds")
if mibBuilder.loadTexts:
    cspFarEndTotalESs.setReference(" RFC2558 ")
if mibBuilder.loadTexts:
    cspFarEndTotalESs.setDescription("The number of Errored Seconds encountered by a SONET/SDH far end path in the last 24 hours.")
_CspFarEndTotalSESs_Type = Gauge32
_CspFarEndTotalSESs_Object = MibTableColumn
cspFarEndTotalSESs = _CspFarEndTotalSESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 5, 2, 1, 2),
    _CspFarEndTotalSESs_Type()
)
cspFarEndTotalSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cspFarEndTotalSESs.setStatus("current")
if mibBuilder.loadTexts:
    cspFarEndTotalSESs.setUnits("severely errored seconds")
if mibBuilder.loadTexts:
    cspFarEndTotalSESs.setReference(" RFC2558 ")
if mibBuilder.loadTexts:
    cspFarEndTotalSESs.setDescription("The number of Severely Errored Seconds encountered by a SONET/SDH far end path in the last 24 hours.")
_CspFarEndTotalCVs_Type = Gauge32
_CspFarEndTotalCVs_Object = MibTableColumn
cspFarEndTotalCVs = _CspFarEndTotalCVs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 5, 2, 1, 3),
    _CspFarEndTotalCVs_Type()
)
cspFarEndTotalCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cspFarEndTotalCVs.setStatus("current")
if mibBuilder.loadTexts:
    cspFarEndTotalCVs.setUnits("coding violations")
if mibBuilder.loadTexts:
    cspFarEndTotalCVs.setReference(" RFC2558 ")
if mibBuilder.loadTexts:
    cspFarEndTotalCVs.setDescription("The number of Coding Violations encountered by a SONET/SDH far end path in the last 24 hours.")
_CspFarEndTotalUASs_Type = Gauge32
_CspFarEndTotalUASs_Object = MibTableColumn
cspFarEndTotalUASs = _CspFarEndTotalUASs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 5, 2, 1, 4),
    _CspFarEndTotalUASs_Type()
)
cspFarEndTotalUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cspFarEndTotalUASs.setStatus("current")
if mibBuilder.loadTexts:
    cspFarEndTotalUASs.setUnits("unavailable seconds")
if mibBuilder.loadTexts:
    cspFarEndTotalUASs.setReference(" RFC2558 ")
if mibBuilder.loadTexts:
    cspFarEndTotalUASs.setDescription("The number of Unavailable Seconds encountered by a SONET/SDH far end path in the last 24 hours.")
_CspTraceTable_Object = MibTable
cspTraceTable = _CspTraceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 5, 3)
)
if mibBuilder.loadTexts:
    cspTraceTable.setStatus("current")
if mibBuilder.loadTexts:
    cspTraceTable.setDescription("The SONET/SDH Path Trace table. This table contains objects for tracing the sonet path.")
_CspTraceEntry_Object = MibTableRow
cspTraceEntry = _CspTraceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 5, 3, 1)
)
cspTraceEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cspTraceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cspTraceEntry.setDescription("An entry in the SONET/SDH Path Trace table. The entries exist for active sonet lines. The objects in this table are used to verify continued connection between the two ends of the line.")


class _CspTraceToTransmit_Type(OctetString):
    """Custom type cspTraceToTransmit based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(64, 64),
    )


_CspTraceToTransmit_Type.__name__ = "OctetString"
_CspTraceToTransmit_Object = MibTableColumn
cspTraceToTransmit = _CspTraceToTransmit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 5, 3, 1, 1),
    _CspTraceToTransmit_Type()
)
cspTraceToTransmit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cspTraceToTransmit.setStatus("current")
if mibBuilder.loadTexts:
    cspTraceToTransmit.setReference("GR-253-CORE")
if mibBuilder.loadTexts:
    cspTraceToTransmit.setDescription("Sonet Path Trace To Transmit. The trace string is repetitively transmited so that a trace receiving terminal can verify its continued receiving terminal can verify its continued connection to the intended transmitter. The default value is a zero-length string. Unless this object is set to a non-zero length string, tracing will not be performed.")


class _CspTraceToExpect_Type(OctetString):
    """Custom type cspTraceToExpect based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(64, 64),
    )


_CspTraceToExpect_Type.__name__ = "OctetString"
_CspTraceToExpect_Object = MibTableColumn
cspTraceToExpect = _CspTraceToExpect_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 5, 3, 1, 2),
    _CspTraceToExpect_Type()
)
cspTraceToExpect.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cspTraceToExpect.setStatus("current")
if mibBuilder.loadTexts:
    cspTraceToExpect.setReference("GR-253-CORE")
if mibBuilder.loadTexts:
    cspTraceToExpect.setDescription("Sonet Path Trace To Expect. The receiving terminal verifies if the incoming string matches this string. The value of 'cspTraceFailure' indicates whether a trace mismatch occured. The default value is a zero-length string.")
_CspTraceFailure_Type = TruthValue
_CspTraceFailure_Object = MibTableColumn
cspTraceFailure = _CspTraceFailure_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 5, 3, 1, 3),
    _CspTraceFailure_Type()
)
cspTraceFailure.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cspTraceFailure.setStatus("current")
if mibBuilder.loadTexts:
    cspTraceFailure.setReference("GR-253-CORE")
if mibBuilder.loadTexts:
    cspTraceFailure.setDescription("The value of this object is set to 'true' when Sonet Path received trace does not match the 'cspTraceToExpect'.")


class _CspTraceReceived_Type(OctetString):
    """Custom type cspTraceReceived based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(64, 64),
    )


_CspTraceReceived_Type.__name__ = "OctetString"
_CspTraceReceived_Object = MibTableColumn
cspTraceReceived = _CspTraceReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 5, 3, 1, 4),
    _CspTraceReceived_Type()
)
cspTraceReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cspTraceReceived.setStatus("current")
if mibBuilder.loadTexts:
    cspTraceReceived.setReference("GR-253-CORE")
if mibBuilder.loadTexts:
    cspTraceReceived.setDescription("This object is used to view the Sonet Path Trace that is received by the receiving terminal.")
_CsStats_ObjectIdentity = ObjectIdentity
csStats = _CsStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 6)
)
_CsStatsTable_Object = MibTable
csStatsTable = _CsStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 6, 1)
)
if mibBuilder.loadTexts:
    csStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    csStatsTable.setDescription("The SONET/SDH Section statistics table. This table maintains the number of times the line encountered Loss of Signal(LOS), Loss of frame(LOF), Alarm Indication signals(AISs), Remote failure indications(RFIs).")
_CsStatsEntry_Object = MibTableRow
csStatsEntry = _CsStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 6, 1, 1)
)
csStatsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    csStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    csStatsEntry.setDescription("An entry in the SONET/SDH statistics table. These are realtime statistics for the Sonet section, line and path layers. The statistics are gathered for each sonet line. An entry is created automatically and is indexed by ifIndex.")
_CssLOSs_Type = Counter32
_CssLOSs_Object = MibTableColumn
cssLOSs = _CssLOSs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 6, 1, 1, 1),
    _CssLOSs_Type()
)
cssLOSs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssLOSs.setStatus("current")
if mibBuilder.loadTexts:
    cssLOSs.setUnits("loss of signals")
if mibBuilder.loadTexts:
    cssLOSs.setReference(" RFC2558 ")
if mibBuilder.loadTexts:
    cssLOSs.setDescription("The number of Loss of signals(LOS) encountered by a SONET/SDH Section. A high value for this object may indicate a problem with the Sonet Section layer.")
_CssLOFs_Type = Counter32
_CssLOFs_Object = MibTableColumn
cssLOFs = _CssLOFs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 6, 1, 1, 2),
    _CssLOFs_Type()
)
cssLOFs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssLOFs.setStatus("current")
if mibBuilder.loadTexts:
    cssLOFs.setUnits("loss of frames")
if mibBuilder.loadTexts:
    cssLOFs.setReference(" RFC2558 ")
if mibBuilder.loadTexts:
    cssLOFs.setDescription("The number of Loss of Frames (LOF) encountered by a SONET/SDH Section. A high value for this object may indicate a problem with the Sonet Section layer.")
_CslAISs_Type = Counter32
_CslAISs_Object = MibTableColumn
cslAISs = _CslAISs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 6, 1, 1, 3),
    _CslAISs_Type()
)
cslAISs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslAISs.setStatus("current")
if mibBuilder.loadTexts:
    cslAISs.setUnits("alarm indication signals")
if mibBuilder.loadTexts:
    cslAISs.setReference(" RFC2558 ")
if mibBuilder.loadTexts:
    cslAISs.setDescription("The number of alarm indication signals(AIS) encountered by a SONET/SDH Line. A high value for this object may indicate a problem with the Sonet Line layer.")
_CslRFIs_Type = Counter32
_CslRFIs_Object = MibTableColumn
cslRFIs = _CslRFIs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 6, 1, 1, 4),
    _CslRFIs_Type()
)
cslRFIs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslRFIs.setStatus("current")
if mibBuilder.loadTexts:
    cslRFIs.setUnits("remote failure indications")
if mibBuilder.loadTexts:
    cslRFIs.setReference(" RFC2558 ")
if mibBuilder.loadTexts:
    cslRFIs.setDescription("The number of remote failure indications (RFI) encountered by a SONET/SDH Line. A high value for this object may indicate a problem with the Sonet Line layer.")
_CspAISs_Type = Counter32
_CspAISs_Object = MibTableColumn
cspAISs = _CspAISs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 6, 1, 1, 5),
    _CspAISs_Type()
)
cspAISs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cspAISs.setStatus("current")
if mibBuilder.loadTexts:
    cspAISs.setUnits("alarm indication signals")
if mibBuilder.loadTexts:
    cspAISs.setReference(" RFC2558 ")
if mibBuilder.loadTexts:
    cspAISs.setDescription("The number of alarm indication signals (AIS) encountered by a SONET/SDH Path. A high value for this object may indicate a problem with the Sonet Path layer.")
_CspRFIs_Type = Counter32
_CspRFIs_Object = MibTableColumn
cspRFIs = _CspRFIs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 6, 1, 1, 6),
    _CspRFIs_Type()
)
cspRFIs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cspRFIs.setStatus("current")
if mibBuilder.loadTexts:
    cspRFIs.setUnits("remote failure indications")
if mibBuilder.loadTexts:
    cspRFIs.setReference(" RFC2558 ")
if mibBuilder.loadTexts:
    cspRFIs.setDescription("The number of remote failure indications (RFI) encountered by a SONET/SDH Path. A high value for this object may indicate a problem with the Sonet Path layer.")
_CspConfig_ObjectIdentity = ObjectIdentity
cspConfig = _CspConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 7)
)
_CspConfigTable_Object = MibTable
cspConfigTable = _CspConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 7, 1)
)
if mibBuilder.loadTexts:
    cspConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cspConfigTable.setDescription("Cisco extension to SONET Path current table.")
_CspConfigEntry_Object = MibTableRow
cspConfigEntry = _CspConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 7, 1, 1)
)
if mibBuilder.loadTexts:
    cspConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cspConfigEntry.setDescription("An entry in Cisco extension to the SONET path current table.")


class _CspSonetPathPayload_Type(Integer32):
    """Custom type cspSonetPathPayload based on Integer32"""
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
              9)
        )
    )
    namedValues = NamedValues(
        *(("unequipped", 1),
          ("unspecified", 2),
          ("ds3", 3),
          ("vt15vc11", 4),
          ("vt2vc12", 5),
          ("atmCell", 6),
          ("hdlcFr", 7),
          ("e3", 8),
          ("vtStructured", 9))
    )


_CspSonetPathPayload_Type.__name__ = "Integer32"
_CspSonetPathPayload_Object = MibTableColumn
cspSonetPathPayload = _CspSonetPathPayload_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 7, 1, 1, 1),
    _CspSonetPathPayload_Type()
)
cspSonetPathPayload.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cspSonetPathPayload.setStatus("current")
if mibBuilder.loadTexts:
    cspSonetPathPayload.setReference("Telcordia GR-253, ITU G.707")
if mibBuilder.loadTexts:
    cspSonetPathPayload.setDescription("Specifies the payload carried by the SONET/SDH Path. The payload specification corresponds to C2 (Signal Label) overhead byte in SONET/SDH Path Overhead: unequipped(1) : Path is not provisioned to carry any payload. unspecified(2) : Path is carrying an unspecifed payload. ds3(3) : Path is carrying a DS3 path as payload. vt15vc11(4) : Path is carrying SONET-VT1.5/SDH-VC11 payload. vt2vc12(5) : Path is carrying SONET-VT2/SDH-VC12 as payload. atmCell(6) : Path is carrying ATM Cells as payload. hdlcFr(7) : Path is carrying Frame Relay (HDLC) payload. e3(8) : Path is carrying an E3 path as payload. vtStructured(9) : Path is carrying VTGs/TUG3s/TUG2s which may each carry a different payload. A write operation on this object will result in update to C2 overhead byte in the Path Overhead.")


class _CspTributaryMappingType_Type(Integer32):
    """Custom type cspTributaryMappingType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("asynchronous", 1),
          ("byteSynchronous", 2))
    )


_CspTributaryMappingType_Type.__name__ = "Integer32"
_CspTributaryMappingType_Object = MibTableColumn
cspTributaryMappingType = _CspTributaryMappingType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 7, 1, 1, 2),
    _CspTributaryMappingType_Type()
)
cspTributaryMappingType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cspTributaryMappingType.setStatus("current")
if mibBuilder.loadTexts:
    cspTributaryMappingType.setDescription("This object represents the VT/VC mapping type. asynchronous: In this mode, the channel structure of DS1/E1 is neither visible nor preserved. byteSynchronous: In this mode, the DS0 signals inside the VT/VC can be found and extracted from the frame. The initial value is asynchronous(1).")


class _CspSignallingTransportMode_Type(Integer32):
    """Custom type cspSignallingTransportMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("notApplicable", 1),
          ("signallingTransferMode", 2),
          ("clearMode", 3))
    )


_CspSignallingTransportMode_Type.__name__ = "Integer32"
_CspSignallingTransportMode_Object = MibTableColumn
cspSignallingTransportMode = _CspSignallingTransportMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 7, 1, 1, 3),
    _CspSignallingTransportMode_Type()
)
cspSignallingTransportMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cspSignallingTransportMode.setStatus("current")
if mibBuilder.loadTexts:
    cspSignallingTransportMode.setDescription("This object represents the mode used to transport DS0 Signalling information for T1 byteSynchronous mapping (GR253). In signallingTransferMode(2), the robbed-bit signalling is transferred to the VT header. In clearMode(3), only the framing bit is transferred to the VT header. The initial value is signallingTransferMode(2) if csTributaryMappingType is byteSynchronous. For asynchronous mapping, it is notApplicable(1). The value notApplicable(1) can not be set. ")


class _CspTributaryGroupingType_Type(Integer32):
    """Custom type cspTributaryGroupingType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("notApplicable", 1),
          ("au3Grouping", 2),
          ("au4Grouping", 3))
    )


_CspTributaryGroupingType_Type.__name__ = "Integer32"
_CspTributaryGroupingType_Object = MibTableColumn
cspTributaryGroupingType = _CspTributaryGroupingType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 7, 1, 1, 4),
    _CspTributaryGroupingType_Type()
)
cspTributaryGroupingType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cspTributaryGroupingType.setStatus("current")
if mibBuilder.loadTexts:
    cspTributaryGroupingType.setReference("ITU-T,G707, Section 6 Basic Multiplexing Priciples ")
if mibBuilder.loadTexts:
    cspTributaryGroupingType.setDescription("This object represents the method used to group VCs into an STM-1 signal. Applicable only to SDH. au3Grouping: STM1<-AU-3<-TUG-2<-TU-12<-VC12 or STM1<-AU-3<-TUG-2<-TU-11<-VC11. au4Grouping: STM1<-AU-4<-TUG-3<-TUG-2<-TU-12<-VC12 or STM1<-AU-4<-TUG-3<-TUG-2<-TU-11<-VC11. The initial value is au3Grouping(2) for SDH and notApplicable(1) for SONET. ")
_CsNotifications_ObjectIdentity = ObjectIdentity
csNotifications = _CsNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 8)
)


class _CsNotificationsEnabled_Type(TruthValue):
    """Custom type csNotificationsEnabled based on TruthValue"""
    defaultValue = 2


_CsNotificationsEnabled_Type.__name__ = "TruthValue"
_CsNotificationsEnabled_Object = MibScalar
csNotificationsEnabled = _CsNotificationsEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 8, 1),
    _CsNotificationsEnabled_Type()
)
csNotificationsEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csNotificationsEnabled.setStatus("current")
if mibBuilder.loadTexts:
    csNotificationsEnabled.setDescription("This object controls if the generation of ciscoSonetSectionStatusChange, ciscoSonetLineStatusChange, ciscoSonetPathStatusChange and ciscoSonetVTStatusChange notifications is enabled. If the value of this object is 'true(1)', then all notifications in this MIB are enabled; otherwise they are disabled.")
_CsAu4Tug3Config_ObjectIdentity = ObjectIdentity
csAu4Tug3Config = _CsAu4Tug3Config_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 9)
)
_CsAu4Tug3ConfigTable_Object = MibTable
csAu4Tug3ConfigTable = _CsAu4Tug3ConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 9, 1)
)
if mibBuilder.loadTexts:
    csAu4Tug3ConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    csAu4Tug3ConfigTable.setReference("ITU-T, G.707")
if mibBuilder.loadTexts:
    csAu4Tug3ConfigTable.setDescription("This table contains objects to configure the VC( Virtual Container) related properties of a TUG-3 within a AU-4 paths. This table allows creation of following multiplexing structure: STM-1/AU-4/TUG-3/TU-3/DS3 STM-1/AU-4/TUG-3/TU-3/E3 STM-1/AU-4/TUG-3/TUG-2/TU-11/DS1 STM-1/AU-4/TUG-3/TUG-2/TU-12/E1 Three entries are created in this table for a given AU-4 path when cspSonetPathPayload object is set to one of the following: vt15vc11(4), vt2vc12(5), ds3(3), e3(8), vtStructured(9) ")
_CsAu4Tug3ConfigEntry_Object = MibTableRow
csAu4Tug3ConfigEntry = _CsAu4Tug3ConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 9, 1, 1)
)
csAu4Tug3ConfigEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-SONET-MIB", "csAu4Tug3"),
)
if mibBuilder.loadTexts:
    csAu4Tug3ConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    csAu4Tug3ConfigEntry.setDescription("There is an entry in this table for each TUG-3 within a AU-4 SDH path that supports SDH virtual container VC-4. The ifIndex value represents an entry in ifTable with ifType = sonetPath(50).The ifTable entry applicable for this entry belongs to AU-4 path.")


class _CsAu4Tug3_Type(Integer32):
    """Custom type csAu4Tug3 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 3),
    )


_CsAu4Tug3_Type.__name__ = "Integer32"
_CsAu4Tug3_Object = MibTableColumn
csAu4Tug3 = _CsAu4Tug3_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 9, 1, 1, 1),
    _CsAu4Tug3_Type()
)
csAu4Tug3.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csAu4Tug3.setStatus("current")
if mibBuilder.loadTexts:
    csAu4Tug3.setReference("ITU-T G.707 for SDH Multiplexing hierarchy.")
if mibBuilder.loadTexts:
    csAu4Tug3.setDescription("This object represents the TUG-3 number.")


class _CsAu4Tug3Payload_Type(Integer32):
    """Custom type csAu4Tug3Payload based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("vc11", 2),
          ("vc12", 3),
          ("tu3ds3", 4),
          ("tu3e3", 5))
    )


_CsAu4Tug3Payload_Type.__name__ = "Integer32"
_CsAu4Tug3Payload_Object = MibTableColumn
csAu4Tug3Payload = _CsAu4Tug3Payload_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 1, 9, 1, 1, 2),
    _CsAu4Tug3Payload_Type()
)
csAu4Tug3Payload.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csAu4Tug3Payload.setStatus("current")
if mibBuilder.loadTexts:
    csAu4Tug3Payload.setDescription("This object is used for configuring the payload for the tributary group. The possible values are : vc11 : When set to 'vc11' following things are done: - 28 entries created in ifTable for TU-11 with ifType = sonetVT(51) - 28 entries created in ifTable for DS1 with ifType = ds1(18) STM1<-AU-4<-TUG-3<-TUG-2<-TU-11<-VC11 vc12 : When set to 'vc12' following things are done: - 21 entries created in ifTable for TU-12 with ifType = sonetVT(51) - 21 entries created in ifTable for E1 with ifType = ds1(18) STM1<-AU-4<-TUG-3<-TUG-2<-TU-12<-VC12 tu3ds3 : When set to 'tu3ds3' following things are done: - 1 entry created in ifTable for TU-3 with ifType = sonetVT(51) - 1 entry created in ifTable for DS3 with ifType = ds3(30) STM1<-AU-4<-TUG-3<-TU-3<-VC3 tu3e3 : When set to 'tu3e3' following things are done: - 1 entry created in ifTable for TU-3 with ifType = sonetVT(51) - 1 entry created in ifTable for E3 with ifType = ds3(30) STM1<-AU-4<-TUG-3<-TU-3<-VC3 The value 'other' can not be set. ")
_CiscoSonetMIBConformance_ObjectIdentity = ObjectIdentity
ciscoSonetMIBConformance = _CiscoSonetMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 3)
)
_CiscoSonetMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoSonetMIBCompliances = _CiscoSonetMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 3, 1)
)
_CiscoSonetMIBGroups_ObjectIdentity = ObjectIdentity
ciscoSonetMIBGroups = _CiscoSonetMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 3, 2)
)
csConfigEntry.registerAugmentions(
    ("CISCO-SONET-MIB",
     "csVTConfigEntry")
)
csVTConfigEntry.setIndexNames(*csConfigEntry.getIndexNames())
sonetPathCurrentEntry.registerAugmentions(
    ("CISCO-SONET-MIB",
     "cspConfigEntry")
)
cspConfigEntry.setIndexNames(*sonetPathCurrentEntry.getIndexNames())

# Managed Objects groups

ciscoSonetConfMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 3, 2, 1)
)
ciscoSonetConfMIBGroup.setObjects(
      *(("CISCO-SONET-MIB", "csConfigLoopbackType"),
        ("CISCO-SONET-MIB", "csConfigXmtClockSource"),
        ("CISCO-SONET-MIB", "csConfigFrameScramble"),
        ("CISCO-SONET-MIB", "csConfigType"))
)
if mibBuilder.loadTexts:
    ciscoSonetConfMIBGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSonetConfMIBGroup.setDescription("Objects used for configuring Sonet lines.")

ciscoSonetStatsMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 3, 2, 2)
)
ciscoSonetStatsMIBGroup.setObjects(
      *(("CISCO-SONET-MIB", "cssTotalESs"),
        ("CISCO-SONET-MIB", "cssTotalSESs"),
        ("CISCO-SONET-MIB", "cssTotalSEFSs"),
        ("CISCO-SONET-MIB", "cssTotalCVs"),
        ("CISCO-SONET-MIB", "cssLOSs"),
        ("CISCO-SONET-MIB", "cssLOFs"),
        ("CISCO-SONET-MIB", "cslAISs"),
        ("CISCO-SONET-MIB", "cslRFIs"),
        ("CISCO-SONET-MIB", "cspAISs"),
        ("CISCO-SONET-MIB", "cspRFIs"),
        ("CISCO-SONET-MIB", "cslTotalESs"),
        ("CISCO-SONET-MIB", "cslTotalSESs"),
        ("CISCO-SONET-MIB", "cslTotalCVs"),
        ("CISCO-SONET-MIB", "cslTotalUASs"),
        ("CISCO-SONET-MIB", "cslFarEndTotalESs"),
        ("CISCO-SONET-MIB", "cslFarEndTotalSESs"),
        ("CISCO-SONET-MIB", "cslFarEndTotalCVs"),
        ("CISCO-SONET-MIB", "cslFarEndTotalUASs"),
        ("CISCO-SONET-MIB", "cspTotalESs"),
        ("CISCO-SONET-MIB", "cspTotalSESs"),
        ("CISCO-SONET-MIB", "cspTotalCVs"),
        ("CISCO-SONET-MIB", "cspTotalUASs"),
        ("CISCO-SONET-MIB", "cspFarEndTotalESs"),
        ("CISCO-SONET-MIB", "cspFarEndTotalSESs"),
        ("CISCO-SONET-MIB", "cspFarEndTotalCVs"),
        ("CISCO-SONET-MIB", "cspFarEndTotalUASs"))
)
if mibBuilder.loadTexts:
    ciscoSonetStatsMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSonetStatsMIBGroup.setDescription("These are objects related to Sonet line statistics.")

ciscoSonetTraceMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 3, 2, 3)
)
ciscoSonetTraceMIBGroup.setObjects(
      *(("CISCO-SONET-MIB", "cssTraceToTransmit"),
        ("CISCO-SONET-MIB", "cssTraceToExpect"),
        ("CISCO-SONET-MIB", "cssTraceFailure"),
        ("CISCO-SONET-MIB", "cssTraceReceived"),
        ("CISCO-SONET-MIB", "cspTraceToTransmit"),
        ("CISCO-SONET-MIB", "cspTraceToExpect"),
        ("CISCO-SONET-MIB", "cspTraceFailure"),
        ("CISCO-SONET-MIB", "cspTraceReceived"))
)
if mibBuilder.loadTexts:
    ciscoSonetTraceMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSonetTraceMIBGroup.setDescription("Objects related to Sonet line connectivity.")

ciscoSonetApsMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 3, 2, 4)
)
ciscoSonetApsMIBGroup.setObjects(
      *(("CISCO-SONET-MIB", "csApsProtectionIndex"),
        ("CISCO-SONET-MIB", "csApsEnable"),
        ("CISCO-SONET-MIB", "csApsArchMode"),
        ("CISCO-SONET-MIB", "csApsActiveLine"),
        ("CISCO-SONET-MIB", "csApsSigFaultBER"),
        ("CISCO-SONET-MIB", "csApsSigDegradeBER"),
        ("CISCO-SONET-MIB", "csApsWaitToRestore"),
        ("CISCO-SONET-MIB", "csApsDirection"),
        ("CISCO-SONET-MIB", "csApsRevertive"),
        ("CISCO-SONET-MIB", "csApsLineFailureCode"),
        ("CISCO-SONET-MIB", "csApsLineSwitchReason"),
        ("CISCO-SONET-MIB", "csApsDirectionOperational"),
        ("CISCO-SONET-MIB", "csApsArchModeOperational"),
        ("CISCO-SONET-MIB", "csApsChannelProtocol"))
)
if mibBuilder.loadTexts:
    ciscoSonetApsMIBGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSonetApsMIBGroup.setDescription("Objects used for configuring APS over Sonet lines.")

ciscoSonetApsMIBGroup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 3, 2, 5)
)
ciscoSonetApsMIBGroup1.setObjects(
      *(("CISCO-SONET-MIB", "csApsProtectionIndex"),
        ("CISCO-SONET-MIB", "csApsEnable"),
        ("CISCO-SONET-MIB", "csApsArchMode"),
        ("CISCO-SONET-MIB", "csApsActiveLine"),
        ("CISCO-SONET-MIB", "csApsSigFaultBER"),
        ("CISCO-SONET-MIB", "csApsSigDegradeBER"),
        ("CISCO-SONET-MIB", "csApsWaitToRestore"),
        ("CISCO-SONET-MIB", "csApsDirection"),
        ("CISCO-SONET-MIB", "csApsRevertive"),
        ("CISCO-SONET-MIB", "csApsLineFailureCode"),
        ("CISCO-SONET-MIB", "csApsLineSwitchReason"),
        ("CISCO-SONET-MIB", "csApsDirectionOperational"),
        ("CISCO-SONET-MIB", "csApsArchModeOperational"),
        ("CISCO-SONET-MIB", "csApsChannelProtocol"),
        ("CISCO-SONET-MIB", "csApsFailureStatus"),
        ("CISCO-SONET-MIB", "csApsSwitchReason"),
        ("CISCO-SONET-MIB", "csApsPrimarySection"))
)
if mibBuilder.loadTexts:
    ciscoSonetApsMIBGroup1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSonetApsMIBGroup1.setDescription("Objects used for configuring APS over Sonet lines. This group includes 3 new objects in addition to those in the deprecated group ciscoSonetApsMIBGroup.")

ciscoSonetConfMIBGroup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 3, 2, 6)
)
ciscoSonetConfMIBGroup1.setObjects(
      *(("CISCO-SONET-MIB", "csConfigLoopbackType"),
        ("CISCO-SONET-MIB", "csConfigXmtClockSource"),
        ("CISCO-SONET-MIB", "csConfigFrameScramble"),
        ("CISCO-SONET-MIB", "csConfigType"),
        ("CISCO-SONET-MIB", "csConfigRDIPType"),
        ("CISCO-SONET-MIB", "csConfigRDIVType"))
)
if mibBuilder.loadTexts:
    ciscoSonetConfMIBGroup1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSonetConfMIBGroup1.setDescription("Objects used for configuring Sonet lines.")

ciscoSonetVTConfMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 3, 2, 7)
)
ciscoSonetVTConfMIBGroup.setObjects(
      *(("CISCO-SONET-MIB", "csTributaryType"),
        ("CISCO-SONET-MIB", "csTributaryMappingType"),
        ("CISCO-SONET-MIB", "csTributaryFramingType"),
        ("CISCO-SONET-MIB", "csSignallingTransportMode"),
        ("CISCO-SONET-MIB", "csTributaryGroupingType"))
)
if mibBuilder.loadTexts:
    ciscoSonetVTConfMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSonetVTConfMIBGroup.setDescription("Objects used for configuring Sonet Virtual tributaries.")

ciscoSonetPathConfMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 3, 2, 8)
)
ciscoSonetPathConfMIBGroup.setObjects(
    ("CISCO-SONET-MIB", "cspSonetPathPayload")
)
if mibBuilder.loadTexts:
    ciscoSonetPathConfMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSonetPathConfMIBGroup.setDescription("Objects used for configuring Sonet Paths.")

ciscoSonetNotifEnableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 3, 2, 9)
)
ciscoSonetNotifEnableGroup.setObjects(
    ("CISCO-SONET-MIB", "csNotificationsEnabled")
)
if mibBuilder.loadTexts:
    ciscoSonetNotifEnableGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSonetNotifEnableGroup.setDescription("The collection of objects which enable notifications.")

ciscoSonetPathConfMIBGroup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 3, 2, 14)
)
ciscoSonetPathConfMIBGroup1.setObjects(
      *(("CISCO-SONET-MIB", "cspTributaryMappingType"),
        ("CISCO-SONET-MIB", "cspSignallingTransportMode"),
        ("CISCO-SONET-MIB", "cspTributaryGroupingType"))
)
if mibBuilder.loadTexts:
    ciscoSonetPathConfMIBGroup1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSonetPathConfMIBGroup1.setDescription("Objects used for configuring Sonet Paths.")

ciscoSonetAu4Tug3Group = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 3, 2, 15)
)
ciscoSonetAu4Tug3Group.setObjects(
    ("CISCO-SONET-MIB", "csAu4Tug3Payload")
)
if mibBuilder.loadTexts:
    ciscoSonetAu4Tug3Group.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSonetAu4Tug3Group.setDescription("Objects used for configuring AU-4:TUG-3 paths.")


# Notification objects

ciscoSonetSectionStatusChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 0, 1)
)
ciscoSonetSectionStatusChange.setObjects(
      *(("SONET-MIB", "sonetSectionCurrentStatus"),
        ("IF-MIB", "ifDescr"))
)
if mibBuilder.loadTexts:
    ciscoSonetSectionStatusChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSonetSectionStatusChange.setDescription("This notification is generated whenever the value of sonetSectionCurrentStatus changes.")

ciscoSonetLineStatusChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 0, 2)
)
ciscoSonetLineStatusChange.setObjects(
      *(("SONET-MIB", "sonetLineCurrentStatus"),
        ("IF-MIB", "ifDescr"))
)
if mibBuilder.loadTexts:
    ciscoSonetLineStatusChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSonetLineStatusChange.setDescription("This notification is generated whenever the value of sonetLineCurrentStatus changes.")

ciscoSonetPathStatusChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 0, 3)
)
ciscoSonetPathStatusChange.setObjects(
      *(("SONET-MIB", "sonetPathCurrentStatus"),
        ("IF-MIB", "ifDescr"))
)
if mibBuilder.loadTexts:
    ciscoSonetPathStatusChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSonetPathStatusChange.setDescription("This notification is generated whenever the value of sonetPathCurrentStatus changes.")

ciscoSonetVTStatusChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 0, 4)
)
ciscoSonetVTStatusChange.setObjects(
      *(("SONET-MIB", "sonetVTCurrentStatus"),
        ("IF-MIB", "ifDescr"))
)
if mibBuilder.loadTexts:
    ciscoSonetVTStatusChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSonetVTStatusChange.setDescription("This notification is generated whenever the value of sonetVTCurrentStatus changes.")


# Notifications groups

ciscoSonetSectionNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 3, 2, 10)
)
ciscoSonetSectionNotifGroup.setObjects(
    ("CISCO-SONET-MIB", "ciscoSonetSectionStatusChange")
)
if mibBuilder.loadTexts:
    ciscoSonetSectionNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSonetSectionNotifGroup.setDescription("The collection of Section notifications which are required to be implemented.")

ciscoSonetLineNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 3, 2, 11)
)
ciscoSonetLineNotifGroup.setObjects(
    ("CISCO-SONET-MIB", "ciscoSonetLineStatusChange")
)
if mibBuilder.loadTexts:
    ciscoSonetLineNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSonetLineNotifGroup.setDescription("The collection of Line notifications which are required to be implemented.")

ciscoSonetPathNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 3, 2, 12)
)
ciscoSonetPathNotifGroup.setObjects(
    ("CISCO-SONET-MIB", "ciscoSonetPathStatusChange")
)
if mibBuilder.loadTexts:
    ciscoSonetPathNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSonetPathNotifGroup.setDescription("The collection of Path notifications which are required to be implemented.")

ciscoSonetVTNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 3, 2, 13)
)
ciscoSonetVTNotifGroup.setObjects(
    ("CISCO-SONET-MIB", "ciscoSonetVTStatusChange")
)
if mibBuilder.loadTexts:
    ciscoSonetVTNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSonetVTNotifGroup.setDescription("The collection of VT notifications which are required to be implemented.")


# Agent capabilities


# Module compliance

ciscoSonetMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 3, 1, 1)
)
ciscoSonetMIBCompliance.setObjects(
      *(("CISCO-SONET-MIB", "ciscoSonetConfMIBGroup"),
        ("CISCO-SONET-MIB", "ciscoSonetStatsMIBGroup"),
        ("CISCO-SONET-MIB", "ciscoSonetTraceMIBGroup"),
        ("CISCO-SONET-MIB", "ciscoSonetApsMIBGroup"))
)
if mibBuilder.loadTexts:
    ciscoSonetMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSonetMIBCompliance.setDescription("The Compliance statement for ciscoSonet management group.")

ciscoSonetMIBCompliance1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 3, 1, 2)
)
ciscoSonetMIBCompliance1.setObjects(
      *(("CISCO-SONET-MIB", "ciscoSonetConfMIBGroup1"),
        ("CISCO-SONET-MIB", "ciscoSonetStatsMIBGroup"),
        ("CISCO-SONET-MIB", "ciscoSonetTraceMIBGroup"),
        ("CISCO-SONET-MIB", "ciscoSonetApsMIBGroup1"),
        ("CISCO-SONET-MIB", "ciscoSonetVTConfMIBGroup"))
)
if mibBuilder.loadTexts:
    ciscoSonetMIBCompliance1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSonetMIBCompliance1.setDescription("The Compliance statement for ciscoSonet management group.")

ciscoSonetMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 3, 1, 3)
)
ciscoSonetMIBCompliance2.setObjects(
      *(("CISCO-SONET-MIB", "ciscoSonetConfMIBGroup1"),
        ("CISCO-SONET-MIB", "ciscoSonetTraceMIBGroup"),
        ("CISCO-SONET-MIB", "ciscoSonetNotifEnableGroup"),
        ("CISCO-SONET-MIB", "ciscoSonetSectionNotifGroup"))
)
if mibBuilder.loadTexts:
    ciscoSonetMIBCompliance2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSonetMIBCompliance2.setDescription("The Compliance statement for ciscoSonet management group.")

ciscoSonetMIBCompliance3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 126, 3, 1, 4)
)
ciscoSonetMIBCompliance3.setObjects(
      *(("CISCO-SONET-MIB", "ciscoSonetConfMIBGroup1"),
        ("CISCO-SONET-MIB", "ciscoSonetTraceMIBGroup"),
        ("CISCO-SONET-MIB", "ciscoSonetNotifEnableGroup"),
        ("CISCO-SONET-MIB", "ciscoSonetSectionNotifGroup"))
)
if mibBuilder.loadTexts:
    ciscoSonetMIBCompliance3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSonetMIBCompliance3.setDescription("The Compliance statement for ciscoSonet management group.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SONET-MIB",
    **{"CsApsLineFailureCode": CsApsLineFailureCode,
       "CsApsLineFailureStatus": CsApsLineFailureStatus,
       "CsApsLineSwitchReason": CsApsLineSwitchReason,
       "ciscoSonetMIB": ciscoSonetMIB,
       "ciscoSonetMIBNotifs": ciscoSonetMIBNotifs,
       "ciscoSonetSectionStatusChange": ciscoSonetSectionStatusChange,
       "ciscoSonetLineStatusChange": ciscoSonetLineStatusChange,
       "ciscoSonetPathStatusChange": ciscoSonetPathStatusChange,
       "ciscoSonetVTStatusChange": ciscoSonetVTStatusChange,
       "ciscoSonetMIBObjects": ciscoSonetMIBObjects,
       "csConfig": csConfig,
       "csConfigTable": csConfigTable,
       "csConfigEntry": csConfigEntry,
       "csConfigLoopbackType": csConfigLoopbackType,
       "csConfigXmtClockSource": csConfigXmtClockSource,
       "csConfigFrameScramble": csConfigFrameScramble,
       "csConfigType": csConfigType,
       "csConfigRDIVType": csConfigRDIVType,
       "csConfigRDIPType": csConfigRDIPType,
       "csVTConfigTable": csVTConfigTable,
       "csVTConfigEntry": csVTConfigEntry,
       "csTributaryType": csTributaryType,
       "csTributaryMappingType": csTributaryMappingType,
       "csTributaryFramingType": csTributaryFramingType,
       "csSignallingTransportMode": csSignallingTransportMode,
       "csTributaryGroupingType": csTributaryGroupingType,
       "csApsConfig": csApsConfig,
       "csApsConfigTable": csApsConfigTable,
       "csApsConfigEntry": csApsConfigEntry,
       "csApsWorkingIndex": csApsWorkingIndex,
       "csApsProtectionIndex": csApsProtectionIndex,
       "csApsEnable": csApsEnable,
       "csApsArchMode": csApsArchMode,
       "csApsActiveLine": csApsActiveLine,
       "csApsSigFaultBER": csApsSigFaultBER,
       "csApsSigDegradeBER": csApsSigDegradeBER,
       "csApsWaitToRestore": csApsWaitToRestore,
       "csApsDirection": csApsDirection,
       "csApsRevertive": csApsRevertive,
       "csApsDirectionOperational": csApsDirectionOperational,
       "csApsArchModeOperational": csApsArchModeOperational,
       "csApsChannelProtocol": csApsChannelProtocol,
       "csApsFailureStatus": csApsFailureStatus,
       "csApsSwitchReason": csApsSwitchReason,
       "csApsPrimarySection": csApsPrimarySection,
       "csApsLineFailureCode": csApsLineFailureCode,
       "csApsLineSwitchReason": csApsLineSwitchReason,
       "csSection": csSection,
       "cssTotalTable": cssTotalTable,
       "cssTotalEntry": cssTotalEntry,
       "cssTotalESs": cssTotalESs,
       "cssTotalSESs": cssTotalSESs,
       "cssTotalSEFSs": cssTotalSEFSs,
       "cssTotalCVs": cssTotalCVs,
       "cssTraceTable": cssTraceTable,
       "cssTraceEntry": cssTraceEntry,
       "cssTraceToTransmit": cssTraceToTransmit,
       "cssTraceToExpect": cssTraceToExpect,
       "cssTraceFailure": cssTraceFailure,
       "cssTraceReceived": cssTraceReceived,
       "csLine": csLine,
       "cslTotalTable": cslTotalTable,
       "cslTotalEntry": cslTotalEntry,
       "cslTotalESs": cslTotalESs,
       "cslTotalSESs": cslTotalSESs,
       "cslTotalCVs": cslTotalCVs,
       "cslTotalUASs": cslTotalUASs,
       "cslFarEndTotalTable": cslFarEndTotalTable,
       "cslFarEndTotalEntry": cslFarEndTotalEntry,
       "cslFarEndTotalESs": cslFarEndTotalESs,
       "cslFarEndTotalSESs": cslFarEndTotalSESs,
       "cslFarEndTotalCVs": cslFarEndTotalCVs,
       "cslFarEndTotalUASs": cslFarEndTotalUASs,
       "csPath": csPath,
       "cspTotalTable": cspTotalTable,
       "cspTotalEntry": cspTotalEntry,
       "cspTotalESs": cspTotalESs,
       "cspTotalSESs": cspTotalSESs,
       "cspTotalCVs": cspTotalCVs,
       "cspTotalUASs": cspTotalUASs,
       "cspFarEndTotalTable": cspFarEndTotalTable,
       "cspFarEndTotalEntry": cspFarEndTotalEntry,
       "cspFarEndTotalESs": cspFarEndTotalESs,
       "cspFarEndTotalSESs": cspFarEndTotalSESs,
       "cspFarEndTotalCVs": cspFarEndTotalCVs,
       "cspFarEndTotalUASs": cspFarEndTotalUASs,
       "cspTraceTable": cspTraceTable,
       "cspTraceEntry": cspTraceEntry,
       "cspTraceToTransmit": cspTraceToTransmit,
       "cspTraceToExpect": cspTraceToExpect,
       "cspTraceFailure": cspTraceFailure,
       "cspTraceReceived": cspTraceReceived,
       "csStats": csStats,
       "csStatsTable": csStatsTable,
       "csStatsEntry": csStatsEntry,
       "cssLOSs": cssLOSs,
       "cssLOFs": cssLOFs,
       "cslAISs": cslAISs,
       "cslRFIs": cslRFIs,
       "cspAISs": cspAISs,
       "cspRFIs": cspRFIs,
       "cspConfig": cspConfig,
       "cspConfigTable": cspConfigTable,
       "cspConfigEntry": cspConfigEntry,
       "cspSonetPathPayload": cspSonetPathPayload,
       "cspTributaryMappingType": cspTributaryMappingType,
       "cspSignallingTransportMode": cspSignallingTransportMode,
       "cspTributaryGroupingType": cspTributaryGroupingType,
       "csNotifications": csNotifications,
       "csNotificationsEnabled": csNotificationsEnabled,
       "csAu4Tug3Config": csAu4Tug3Config,
       "csAu4Tug3ConfigTable": csAu4Tug3ConfigTable,
       "csAu4Tug3ConfigEntry": csAu4Tug3ConfigEntry,
       "csAu4Tug3": csAu4Tug3,
       "csAu4Tug3Payload": csAu4Tug3Payload,
       "ciscoSonetMIBConformance": ciscoSonetMIBConformance,
       "ciscoSonetMIBCompliances": ciscoSonetMIBCompliances,
       "ciscoSonetMIBCompliance": ciscoSonetMIBCompliance,
       "ciscoSonetMIBCompliance1": ciscoSonetMIBCompliance1,
       "ciscoSonetMIBCompliance2": ciscoSonetMIBCompliance2,
       "ciscoSonetMIBCompliance3": ciscoSonetMIBCompliance3,
       "ciscoSonetMIBGroups": ciscoSonetMIBGroups,
       "ciscoSonetConfMIBGroup": ciscoSonetConfMIBGroup,
       "ciscoSonetStatsMIBGroup": ciscoSonetStatsMIBGroup,
       "ciscoSonetTraceMIBGroup": ciscoSonetTraceMIBGroup,
       "ciscoSonetApsMIBGroup": ciscoSonetApsMIBGroup,
       "ciscoSonetApsMIBGroup1": ciscoSonetApsMIBGroup1,
       "ciscoSonetConfMIBGroup1": ciscoSonetConfMIBGroup1,
       "ciscoSonetVTConfMIBGroup": ciscoSonetVTConfMIBGroup,
       "ciscoSonetPathConfMIBGroup": ciscoSonetPathConfMIBGroup,
       "ciscoSonetNotifEnableGroup": ciscoSonetNotifEnableGroup,
       "ciscoSonetSectionNotifGroup": ciscoSonetSectionNotifGroup,
       "ciscoSonetLineNotifGroup": ciscoSonetLineNotifGroup,
       "ciscoSonetPathNotifGroup": ciscoSonetPathNotifGroup,
       "ciscoSonetVTNotifGroup": ciscoSonetVTNotifGroup,
       "ciscoSonetPathConfMIBGroup1": ciscoSonetPathConfMIBGroup1,
       "ciscoSonetAu4Tug3Group": ciscoSonetAu4Tug3Group}
)
