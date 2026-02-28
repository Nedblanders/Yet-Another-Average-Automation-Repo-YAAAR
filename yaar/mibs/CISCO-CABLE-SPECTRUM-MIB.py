# SNMP MIB module (CISCO-CABLE-SPECTRUM-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CABLE-SPECTRUM-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:08:03 2026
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
 InterfaceIndexOrZero,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
    "InterfaceIndexOrZero",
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

(DateAndTime,
 DisplayString,
 MacAddress,
 PhysAddress,
 RowStatus,
 StorageType,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoCableSpectrumMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 114)
)
if mibBuilder.loadTexts:
    ciscoCableSpectrumMIB.setRevisions(
        ("2011-04-08 00:00",
         "2006-10-10 00:00",
         "2004-09-05 00:00",
         "2004-07-14 00:00",
         "2004-03-02 00:00",
         "2003-06-18 00:00",
         "2002-06-10 00:00",
         "2001-02-01 00:00",
         "2000-08-18 00:00",
         "2000-04-24 00:00")
    )
if mibBuilder.loadTexts:
    ciscoCableSpectrumMIB.setLastUpdated("201104080000Z")
if mibBuilder.loadTexts:
    ciscoCableSpectrumMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCableSpectrumMIB.setContactInfo("Cisco Systems Customer Service Postal: cisco Systems 170 West Tasman Drive San Jose, CA 95134 U.S.A. Tel: +1 800 553-NETS E-mail: cs-ubr@cisco.com")
if mibBuilder.loadTexts:
    ciscoCableSpectrumMIB.setDescription("This is the MIB Module for Cable Spectrum Management for DOCSIS-compliant Cable Modem Termination Systems (CMTS). Spectrum management is a software/hardware feature provided in the CMTS so that the CMTS may sense both downstream and upstream plant impairments, report them to a management entity, and automatically mitigate them where possible. The CMTS directly senses upstream transmission errors.It may also indirectly monitor the condition of the plant by keeping a record of modem state changes. It is desireable to perform these functions without reducing throughput or latency and without creating additional packet overhead on the RF plant. The purpose of cable Spectrum Management is to prevent long term service interruptions caused by upstream noise events in the cable plant. It is also used for fault management and trouble shooting the cable network. When modems are detected to go on-line and off-line by flap detectors, the cable operators can look at the flap list and spectrum tables to determine the possible causes.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CCSFrequency(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(5000, 85000),
    )

    if mibBuilder.loadTexts:
        description = "This data type represents the frequency. The unit is in KHz. A range of 5000KHz to 42000KHz is appropriate for a cable plant using a North American Sub-Split channel plan. The spectrum range has been expanded to accommodate an upper edge of 65000KHz for some European channel plans. The spectrum range has been further expanded with DOCSIS 3.0 to an upper edge of 85000KHz.If DOCSIS is extended to cover other types of channel plans (and frequency allocations) this object will be modified accordingly."


class CCSMeasuredFrequency(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(4000, 85000),
    )

    if mibBuilder.loadTexts:
        description = "This data type represents the actual measured frequency. The unit is in KHz."


class CCSRequestOperation(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("none", 0),
          ("start", 1),
          ("abort", 2))
    )

    if mibBuilder.loadTexts:
        description = "The CCSRequestOperation is used to control various spectrum tests. It has the following defined values: - 'none', initial value at row creation and also indicates test completion; - 'start', which is used to start the test; - 'abort', which is used to abort the test;"


class CCSRequestOperState(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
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
        *(("idle", 0),
          ("pending", 1),
          ("running", 2),
          ("noError", 3),
          ("aborted", 4),
          ("notOnLine", 5),
          ("invalidMac", 6),
          ("timeOut", 7),
          ("fftBusy", 8),
          ("fftFailed", 9),
          ("others", 10))
    )

    if mibBuilder.loadTexts:
        description = "The CCSRequestOperState is used to represent the current test status. It has the following defined values: - 'idle', which indicates the test has not been initiated; - 'pending', which indicates the test is in the pending queue; - 'running', which indicates the test is in process; - 'noError', which indicates the test has completed without error; - 'aborted', which indicates the test was stopped before the test was completed; - 'notOnLine', which indicates the Mac Address is not online; - 'invalidMac', which indicates the Mac Address is not valid; - 'timeOut', which indicates timeout has occurred while receiving data from DSP; - 'fftBusy', which indicates the FFT is busy; - 'fftFailed', which indicates the FFT is failed due to a hardware problem; - 'others', other errors;"


# MIB Managed Objects in the order of their OIDs

_CiscoCableSpectrumMIBObjects_ObjectIdentity = ObjectIdentity
ciscoCableSpectrumMIBObjects = _CiscoCableSpectrumMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1)
)
_CcsFlapObjects_ObjectIdentity = ObjectIdentity
ccsFlapObjects = _CcsFlapObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1)
)


class _CcsFlapListMaxSize_Type(Integer32):
    """Custom type ccsFlapListMaxSize based on Integer32"""
    defaultValue = 100

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65536),
    )


_CcsFlapListMaxSize_Type.__name__ = "Integer32"
_CcsFlapListMaxSize_Object = MibScalar
ccsFlapListMaxSize = _CcsFlapListMaxSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 1),
    _CcsFlapListMaxSize_Type()
)
ccsFlapListMaxSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccsFlapListMaxSize.setStatus("current")
if mibBuilder.loadTexts:
    ccsFlapListMaxSize.setUnits("modems")
if mibBuilder.loadTexts:
    ccsFlapListMaxSize.setDescription("The maximum number of flapped modem entries (ccsCmFlapEntry) per Cable downstream interface that can be reported in the ccsCmFlapTable. If the Cable downstream interface has more flapped modems than the ccsFlapListMaxSize, some of the flapped modems will not be shown in the ccsCmFlapTable. In this case, the users may want to increase the ccsFlapMaxSize.")


class _CcsFlapListCurrentSize_Type(Gauge32):
    """Custom type ccsFlapListCurrentSize based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65536),
    )


_CcsFlapListCurrentSize_Type.__name__ = "Gauge32"
_CcsFlapListCurrentSize_Object = MibScalar
ccsFlapListCurrentSize = _CcsFlapListCurrentSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 2),
    _CcsFlapListCurrentSize_Type()
)
ccsFlapListCurrentSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsFlapListCurrentSize.setStatus("current")
if mibBuilder.loadTexts:
    ccsFlapListCurrentSize.setUnits("modems")
if mibBuilder.loadTexts:
    ccsFlapListCurrentSize.setDescription("The total number of flapped modem entries (ccsCmFlapEntry) that reported in the ccsCmFlapTable. The maximum value will be ccsFlapListMaxSize * <no of downstreams>.")


class _CcsFlapAging_Type(Integer32):
    """Custom type ccsFlapAging based on Integer32"""
    defaultValue = 10080

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 86400),
    )


_CcsFlapAging_Type.__name__ = "Integer32"
_CcsFlapAging_Object = MibScalar
ccsFlapAging = _CcsFlapAging_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 3),
    _CcsFlapAging_Type()
)
ccsFlapAging.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccsFlapAging.setStatus("current")
if mibBuilder.loadTexts:
    ccsFlapAging.setUnits("minutes")
if mibBuilder.loadTexts:
    ccsFlapAging.setDescription("The flap entry aging threshold. Periodically, the aging process scans through the flap list and removes the cable modems that have not flapped for that many minutes.")


class _CcsFlapInsertionTime_Type(Integer32):
    """Custom type ccsFlapInsertionTime based on Integer32"""
    defaultValue = 90

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(60, 86400),
    )


_CcsFlapInsertionTime_Type.__name__ = "Integer32"
_CcsFlapInsertionTime_Object = MibScalar
ccsFlapInsertionTime = _CcsFlapInsertionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 4),
    _CcsFlapInsertionTime_Type()
)
ccsFlapInsertionTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccsFlapInsertionTime.setStatus("current")
if mibBuilder.loadTexts:
    ccsFlapInsertionTime.setUnits("seconds")
if mibBuilder.loadTexts:
    ccsFlapInsertionTime.setDescription("The insertion-time is an empirically derived, worst-case number of seconds which the cable modem requires to complete registration. The time taken by cable modems to complete their registration is measured by the cable operators and this information helps to determine the insertion time. If the cable modem has not completed the registration stage within this insertion-time setting, the cable modem will be inserted into the flap-list.")
_CcsFlapTable_Object = MibTable
ccsFlapTable = _CcsFlapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 5)
)
if mibBuilder.loadTexts:
    ccsFlapTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccsFlapTable.setDescription("This table keeps the records of modem state changes. It can be used to identify the problematic cable modems. An entry can be deleted from the table but can not be added to the table.")
_CcsFlapEntry_Object = MibTableRow
ccsFlapEntry = _CcsFlapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 5, 1)
)
ccsFlapEntry.setIndexNames(
    (0, "CISCO-CABLE-SPECTRUM-MIB", "ccsFlapMacAddr"),
)
if mibBuilder.loadTexts:
    ccsFlapEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccsFlapEntry.setDescription("List of attributes for an entry in the ccsFlapTable. An entry in this table exists for each cable modem that triggered one of our flap detectors.")
_CcsFlapMacAddr_Type = MacAddress
_CcsFlapMacAddr_Object = MibTableColumn
ccsFlapMacAddr = _CcsFlapMacAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 5, 1, 1),
    _CcsFlapMacAddr_Type()
)
ccsFlapMacAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccsFlapMacAddr.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccsFlapMacAddr.setDescription("MAC address of the Cable Modem's Cable interface which identifies a flap-list entry for a flapping Cable Modem.")
_CcsFlapUpstreamIfIndex_Type = InterfaceIndex
_CcsFlapUpstreamIfIndex_Object = MibTableColumn
ccsFlapUpstreamIfIndex = _CcsFlapUpstreamIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 5, 1, 2),
    _CcsFlapUpstreamIfIndex_Type()
)
ccsFlapUpstreamIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsFlapUpstreamIfIndex.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccsFlapUpstreamIfIndex.setDescription("The ifIndex of the Cable upstream interface whose ifType is docsCableUpstream(129). The CMTS detects a flapping Cable Modem from its Cable upstream interface.")
_CcsFlapDownstreamIfIndex_Type = InterfaceIndex
_CcsFlapDownstreamIfIndex_Object = MibTableColumn
ccsFlapDownstreamIfIndex = _CcsFlapDownstreamIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 5, 1, 3),
    _CcsFlapDownstreamIfIndex_Type()
)
ccsFlapDownstreamIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsFlapDownstreamIfIndex.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccsFlapDownstreamIfIndex.setDescription("The ifIndex of the Cable downstream interface whose ifType is docsCableDownstream(128).")
_CcsFlapInsertionFails_Type = Counter32
_CcsFlapInsertionFails_Object = MibTableColumn
ccsFlapInsertionFails = _CcsFlapInsertionFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 5, 1, 4),
    _CcsFlapInsertionFails_Type()
)
ccsFlapInsertionFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsFlapInsertionFails.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccsFlapInsertionFails.setReference("Data over Cable Radio Frequency Interface specification, Section 7.2.")
if mibBuilder.loadTexts:
    ccsFlapInsertionFails.setDescription("The number of times a Cable Modem registered more frequently than expected. Excessive registration is defined as the presence of a time span between two successive registration cycles which is less than a threshold span (ccsFlapInsertionTime). A Cable Modem may fail the ranging or registration process due to not being able to get an IP address. When the Cable Modem can not finish registration within the insertion time, it retries the process and sends the Initial Maintenance packet again. CMTS will receive the Initial Maintenance packet from the Cable Modem sooner than expected and the Cable Modem is considered a flapping modem. This count may indicate: Intermittent downstream sync loss, or DHCP or modem registration problems. The Flap Count (ccsFlapTotal) will be incremented when this counter is incremented. Discontinuites in the value of this counter can occur if this entry is removed from the table and then re-added, and are indicated by a change in the value of ccsFlapCreateTime.")
_CcsFlapHits_Type = Counter32
_CcsFlapHits_Object = MibTableColumn
ccsFlapHits = _CcsFlapHits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 5, 1, 5),
    _CcsFlapHits_Type()
)
ccsFlapHits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsFlapHits.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccsFlapHits.setDescription("The number of times the CMTS receives the Ranging request from the Cable Modem. The CMTS issues a Station Maintenance transmit opportunity at a typical rate of once every 10 seconds and waits for a Ranging request from the Cable Modem.If the CMTS receives a Ranging request then the Hit count will be increased by 1 If the FlapTotal count is high,both Hits and Misses counts are high, and other counters are relatively low then the flapping is probably caused by the modem going up and down. The Hits and Misses counts are keep-alive polling statistics. The Hits count should be much greater than the Misses count Discontinuites in the value of this counter can occur if this entry is removed from the table and then re-added, and are indicated by a change in the value of ccsFlapCreateTime.")
_CcsFlapMisses_Type = Counter32
_CcsFlapMisses_Object = MibTableColumn
ccsFlapMisses = _CcsFlapMisses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 5, 1, 6),
    _CcsFlapMisses_Type()
)
ccsFlapMisses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsFlapMisses.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccsFlapMisses.setDescription("The number of times the CMTS misses the Ranging request from the Cable Modem. The CMTS issues a Station Maintenance packet every 10 seconds and waits for a Ranging request from the Cable Modem. If the CMTS misses a Ranging request within 25 msec then the Misses count will be incremented. If ccsFlapTotal is high, Hits and Misses are high but ccsFlapPowerAdjustments and ccsFlapInsertionFails are low then the flapping is probably caused by the modem going up and down. Miss counts can indicate: Intermittent upstream, Laser clipping, or Noise bursts. Laser clipping can happen if the signal power is too high when the upstream electrical signal is converted to an optical signal. When it happens the more input produces less output, until finally there is no more increase in output. This phenomena is called laser clipping. Discontinuites in the value of this counter can occur if this entry is removed from the table and then re-added, and are indicated by a change in the value of ccsFlapCreateTime.")
_CcsFlapCrcErrors_Type = Counter32
_CcsFlapCrcErrors_Object = MibTableColumn
ccsFlapCrcErrors = _CcsFlapCrcErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 5, 1, 7),
    _CcsFlapCrcErrors_Type()
)
ccsFlapCrcErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsFlapCrcErrors.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccsFlapCrcErrors.setDescription("The number of times the CMTS upstream receiver flagged a packet with a CRC error. If ccsFlapCrcErrors is high, it indicates the cable upstream may have high noise level. The modem may not be flapping yet but it may be a potential problem. This count can indicate: Intermittent upstream, Laser clipping, or Noise bursts. Laser clipping can happen if the signal power is too high when the upstream electrical signal is converted to an optical signal. When it happens the more input produces less output, until finally there is no more increase in output. This phenomena is called laser clipping. Discontinuites in the value of this counter can occur if this entry is removed from the table and then re-added, and are indicated by a change in the value of ccsFlapCreateTime.")
_CcsFlapPowerAdjustments_Type = Counter32
_CcsFlapPowerAdjustments_Object = MibTableColumn
ccsFlapPowerAdjustments = _CcsFlapPowerAdjustments_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 5, 1, 8),
    _CcsFlapPowerAdjustments_Type()
)
ccsFlapPowerAdjustments.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsFlapPowerAdjustments.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccsFlapPowerAdjustments.setReference("Data over Cable Radio Frequency Interface specification, Section 7.2.")
if mibBuilder.loadTexts:
    ccsFlapPowerAdjustments.setDescription("The number of times the Cable Modem upstream transmit power is adjusted during station maintenance. When the adjustment is greater than the power adjustment threshold the counter will be incremented. The power adjustment threshold is chosen in an implementation-dependent manner. The Flap Count (ccsFlapTotal) will be incremented when this counter is incremented. If ccsFlapTotal is high, ccsFlapPowerAdjustments is high but the Hits and Misses are low and ccsFlapInsertionFails are low then the flapping is probably caused by an improper transmit power level setting at the modem end. This count can indicate: Amplifier degradation, Poor connections, or Wind, moisture, or temperature sensitivity. Discontinuites in the value of this counter can occur if this entry is removed from the table and then re-added, and are indicated by a change in the value of ccsFlapCreateTime.")
_CcsFlapTotal_Type = Counter32
_CcsFlapTotal_Object = MibTableColumn
ccsFlapTotal = _CcsFlapTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 5, 1, 9),
    _CcsFlapTotal_Type()
)
ccsFlapTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsFlapTotal.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccsFlapTotal.setReference("Data over Cable Radio Frequency Interface specification, Appendix B.")
if mibBuilder.loadTexts:
    ccsFlapTotal.setDescription("Whenever the Cable Modem passes flap detection, then the flap counter is increased. There are 3 flap detectors defined: (1) When ccsFlapInsertionFails is increased the Flap count will be increased. (2) When the CMTS receives a Miss followed by a Hit then the Flap count will be increased. (3) When ccsFlapPowerAdjustments is increased the Flap count will be increased. Discontinuites in the value of this counter can occur if this entry is removed from the table and then re-added, and are indicated by a change in the value of ccsFlapCreateTime.")
_CcsFlapLastFlapTime_Type = DateAndTime
_CcsFlapLastFlapTime_Object = MibTableColumn
ccsFlapLastFlapTime = _CcsFlapLastFlapTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 5, 1, 10),
    _CcsFlapLastFlapTime_Type()
)
ccsFlapLastFlapTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsFlapLastFlapTime.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccsFlapLastFlapTime.setDescription("The flap time is set whenever the Cable Modem triggers a flap detector.")
_CcsFlapCreateTime_Type = DateAndTime
_CcsFlapCreateTime_Object = MibTableColumn
ccsFlapCreateTime = _CcsFlapCreateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 5, 1, 11),
    _CcsFlapCreateTime_Type()
)
ccsFlapCreateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsFlapCreateTime.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccsFlapCreateTime.setDescription("The time that this entry was added to the table. If an entry is removed and then later re-added, there may be a discontinuity in the counters associated with this entry. This timestamp can be used to detect those discontinuities.")
_CcsFlapRowStatus_Type = RowStatus
_CcsFlapRowStatus_Object = MibTableColumn
ccsFlapRowStatus = _CcsFlapRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 5, 1, 12),
    _CcsFlapRowStatus_Type()
)
ccsFlapRowStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccsFlapRowStatus.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccsFlapRowStatus.setDescription("Controls and reflects the status of rows in this table. When a cable modem triggers a flap detector, if an entry does not already exist for this cable modem, and ccsFlapListCurrentSize is less than ccsFlapListMaxSize, then an entry will be created in this table. The new instance of this object will be set to active(1). All flapping modems have the status of active(1). Active entries are removed from the table after they have not triggered any additional flap detectors for the period of time defined in ccsFlapAging. Alternatively, setting this instance to destroy(6) will remove the entry immediately. createAndGo(4) and createAndWait(5) are not supported.")
_CcsFlapInsertionFailNum_Type = Unsigned32
_CcsFlapInsertionFailNum_Object = MibTableColumn
ccsFlapInsertionFailNum = _CcsFlapInsertionFailNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 5, 1, 13),
    _CcsFlapInsertionFailNum_Type()
)
ccsFlapInsertionFailNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsFlapInsertionFailNum.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccsFlapInsertionFailNum.setDescription("The number of times a Cable Modem registered more frequently than expected. Excessive registration is defined as the presence of a time span between two successive registration cycles which is less than a threshold span (ccsFlapInsertionTime). A Cable Modem may fail the ranging or registration process due to not being able to get an IP address. When the Cable Modem can not finish registration within the insertion time, it retries the process and sends the Initial Maintenance packet again. CMTS will receive the Initial Maintenance packet from the Cable Modem sooner than expected and the Cable Modem is considered a flapping modem. This object may indicate: Intermittent downstream sync loss, or DHCP or modem registration problems. The Flap number (ccsFlapTotalNum) will be incremented when this object is incremented. This object is going to replace the object ccsFlapInsertionFails and the value of this object can be reset to zero if this entry is removed from the table and then re-added, or if a user resets all the statistical objects for this entry. The value of the object ccsFlapLastResetTime indicates the last reset time.")
_CcsFlapHitNum_Type = Unsigned32
_CcsFlapHitNum_Object = MibTableColumn
ccsFlapHitNum = _CcsFlapHitNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 5, 1, 14),
    _CcsFlapHitNum_Type()
)
ccsFlapHitNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsFlapHitNum.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccsFlapHitNum.setDescription("The number of times the CMTS receives the Ranging request from the Cable Modem. The CMTS issues a Station Maintenance transmit opportunity at a typical rate of once every 10 seconds and waits for a Ranging request from the Cable Modem. If the CMTS receives a Ranging request then the Hit number will be increased by 1 If the FlapTotal object is high, both Hit and Miss objects are high, and other statistical objects are relatively low then the flapping is probably caused by the modem going up and down. The Hit and Miss objects keep-alive polling statistics. The Hit object should be much greater than the Misses count. This object is going to replace the object ccsFlapHits and the value of this object can be reset to zero if this entry is removed from the table and then re-added, or if an user resets all the statistical objects for this entry. The value of the object ccsFlapLastResetTime indicates the last reset time.")
_CcsFlapMissNum_Type = Unsigned32
_CcsFlapMissNum_Object = MibTableColumn
ccsFlapMissNum = _CcsFlapMissNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 5, 1, 15),
    _CcsFlapMissNum_Type()
)
ccsFlapMissNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsFlapMissNum.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccsFlapMissNum.setDescription("The number of times the CMTS misses the Ranging request from the Cable Modem. The CMTS issues a Station Maintenance packet every 10 seconds and waits for a Ranging request from the Cable Modem. If the CMTS misses a Ranging request within 25 msec then the Miss Object will be incremented. If ccsFlapTotalNum is high, Hit and Miss are high but ccsFlapPowerAdjustmentNum and ccsFlapInsertionFailNum are low then the flapping is probably caused by the modem going up and down. Miss object can indicate: Intermittent upstream, Laser clipping, or Noise bursts. Laser clipping can happen if the signal power is too high when the upstream electrical signal is converted to an optical signal. When it happens the more input produces less output, until finally there is no more increase in output. This phenomena is called laser clipping. This object is going to replace the object ccsFlapMisses and the value of this object can be reset to zero if this entry is removed from the table and then re-added, or if an user resets all the statistical objects for this entry. The value of the object ccsFlapLastResetTime indicates the last reset time.")
_CcsFlapCrcErrorNum_Type = Unsigned32
_CcsFlapCrcErrorNum_Object = MibTableColumn
ccsFlapCrcErrorNum = _CcsFlapCrcErrorNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 5, 1, 16),
    _CcsFlapCrcErrorNum_Type()
)
ccsFlapCrcErrorNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsFlapCrcErrorNum.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccsFlapCrcErrorNum.setDescription("The number of times the CMTS upstream receiver flagged a packet with a CRC error. If ccsFlapCrcErrorNum is high, it indicates the cable upstream may have high noise level. The modem may not be flapping yet but it may be a potential problem. This object can indicate: Intermittent upstream, Laser clipping, or Noise bursts. Laser clipping can happen if the signal power is too high when the upstream electrical signal is converted to an optical signal. When it happens the more input produces less output, until finally there is no more increase in output. This phenomena is called laser clipping. This object is going to replace the object ccsFlapCrcErrors and the value of this object can be reset to zero if this entry is removed from the table and then re-added, or if a user resets all the statistical objects for this entry. The value of the object ccsFlapLastResetTime indicates the last reset time.")
_CcsFlapPowerAdjustmentNum_Type = Unsigned32
_CcsFlapPowerAdjustmentNum_Object = MibTableColumn
ccsFlapPowerAdjustmentNum = _CcsFlapPowerAdjustmentNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 5, 1, 17),
    _CcsFlapPowerAdjustmentNum_Type()
)
ccsFlapPowerAdjustmentNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsFlapPowerAdjustmentNum.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccsFlapPowerAdjustmentNum.setDescription("The number of times the Cable Modem upstream transmit power is adjusted during station maintenance. When the adjustment is greater than the power adjustment threshold the number will be incremented. The power adjustment threshold is chosen in an implementation-dependent manner The Flap number (ccsFlapTotalNum) will be incremented when this object is incremented. If ccsFlapTotalNum is high, ccsFlapPowerAdjustmentNum is high but the Hit and Miss are low and ccsFlapInsertionFailNum are low then the flapping is probably caused by an improper transmit power level setting at the modem end. This object can indicate: Amplifier degradation, Poor connections, or Wind, moisture, or temperature sensitivity. This object is going to replace the object ccsFlapPowerAdjustments and the value of this object can be reset to zero if this entry is removed from the table and then re-added, or if a user resets all the statistical objects for this entry. The value of the object ccsFlapLastResetTime indicates the last reset time.")
_CcsFlapTotalNum_Type = Unsigned32
_CcsFlapTotalNum_Object = MibTableColumn
ccsFlapTotalNum = _CcsFlapTotalNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 5, 1, 18),
    _CcsFlapTotalNum_Type()
)
ccsFlapTotalNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsFlapTotalNum.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccsFlapTotalNum.setDescription("Whenever the Cable Modem passes flap detection, then the flap number is increased. There are 3 flap detectors defined: (1) When ccsFlapInsertionFailNum is increased the Flap number will be increased. (2) When the CMTS receives a Miss followed by a Hit then the Flap number will be increased. (3) When ccsFlapPowerAdjustmentNum is increased the Flap number will be increased. This object is going to replace the object ccsFlapTotal and the value of this object can be reset to zero if this entry is removed from the table and then re-added, or if an user resets all the statistical objects for this entry. The value of the object ccsFlapLastResetTime indicates the last reset time.")
_CcsFlapResetNow_Type = TruthValue
_CcsFlapResetNow_Object = MibTableColumn
ccsFlapResetNow = _CcsFlapResetNow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 5, 1, 19),
    _CcsFlapResetNow_Type()
)
ccsFlapResetNow.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccsFlapResetNow.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccsFlapResetNow.setDescription("Setting this object to true(1) will set the following objects of this entry to 0: ccsFlapInsertionFailsNum, ccsFlapHitsNum, ccsFlapMissesNum, ccsFlapCrcErrorsNum, ccsFlapPowerAdjustmentsNum and ccsFlapTotalNum. Setting this object to true does not destroy the entry, so the ccsFlapCreateTime will be unchanged. Reading this object always returns false(2).")
_CcsFlapLastResetTime_Type = DateAndTime
_CcsFlapLastResetTime_Object = MibTableColumn
ccsFlapLastResetTime = _CcsFlapLastResetTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 5, 1, 20),
    _CcsFlapLastResetTime_Type()
)
ccsFlapLastResetTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsFlapLastResetTime.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccsFlapLastResetTime.setDescription("The last time that all the statistical objects of this entry are started from zero. There are several ways to restart the the statistical objects from zero. Setting the object ccsFlapResetNow or ccsFlapResetAll to true via SNMP is one way and and the other way is via command Line Interface. This timestamp can be used to know the last time the statistical objects are started from zero. The special value of all '00'Hs indicates that these statistical objects of this entry in the ccsFlapTable have never been reset.")


class _CcsFlapPowerAdjustThreshold_Type(Integer32):
    """Custom type ccsFlapPowerAdjustThreshold based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_CcsFlapPowerAdjustThreshold_Type.__name__ = "Integer32"
_CcsFlapPowerAdjustThreshold_Object = MibScalar
ccsFlapPowerAdjustThreshold = _CcsFlapPowerAdjustThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 6),
    _CcsFlapPowerAdjustThreshold_Type()
)
ccsFlapPowerAdjustThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccsFlapPowerAdjustThreshold.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccsFlapPowerAdjustThreshold.setUnits("db")
if mibBuilder.loadTexts:
    ccsFlapPowerAdjustThreshold.setDescription("The power adjust threshold. When the power of the modem is adjusted beyond this threshold, the modem will be inserted into the flap-list.")


class _CcsFlapMissThreshold_Type(Unsigned32):
    """Custom type ccsFlapMissThreshold based on Unsigned32"""
    defaultValue = 6

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 12),
    )


_CcsFlapMissThreshold_Type.__name__ = "Unsigned32"
_CcsFlapMissThreshold_Object = MibScalar
ccsFlapMissThreshold = _CcsFlapMissThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 7),
    _CcsFlapMissThreshold_Type()
)
ccsFlapMissThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccsFlapMissThreshold.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccsFlapMissThreshold.setDescription("Per modem miss threshold which triggers polling flap detector. When the number of times a cable modem does not acknowledge a MAC-layer keepalive message from a cable modem card exceeds the miss threshold, the cable modem is placed in the flap list.")
_CcsFlapResetAll_Type = TruthValue
_CcsFlapResetAll_Object = MibScalar
ccsFlapResetAll = _CcsFlapResetAll_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 8),
    _CcsFlapResetAll_Type()
)
ccsFlapResetAll.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccsFlapResetAll.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccsFlapResetAll.setDescription("Setting this object to true(1) causes ccsFlapInsertionFailNum, ccsFlapHitNum, ccsFlapMissNum, ccsFlapCrcErrorNum, ccsFlapPowerAdjustmentNum and ccsFlapTotalNum objects of each entry in ccsFlapTable to be started from zero. Reading this object always returns false(2).")
_CcsFlapClearAll_Type = TruthValue
_CcsFlapClearAll_Object = MibScalar
ccsFlapClearAll = _CcsFlapClearAll_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 9),
    _CcsFlapClearAll_Type()
)
ccsFlapClearAll.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccsFlapClearAll.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccsFlapClearAll.setDescription("Setting this object to true(1) removes all cable modems from flap-list and all the entries in the ccsFlapTable are destroyed. If a modem keeps flapping, the modem will be added again into the flap list and a new entry in the ccsFlapTable will be created. The newly created entry for that modem will have new value of ccsFlapCreateTime and all the statistical objects will be started from zero. Reading this object always returns false(2).")
_CcsFlapLastClearTime_Type = DateAndTime
_CcsFlapLastClearTime_Object = MibScalar
ccsFlapLastClearTime = _CcsFlapLastClearTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 10),
    _CcsFlapLastClearTime_Type()
)
ccsFlapLastClearTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsFlapLastClearTime.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccsFlapLastClearTime.setDescription("The last time that all the entries in the ccsFlapTable are destroyed. There are several ways to destroy all the entries in the ccsFlapTable. Setting the object ccsFlapClearAll to true is one way, and the other way is through Command Line Interface. This timestamp can be used to know when all the entries in the ccsFlapTable are destroyed. The special value of all '00'Hs indicates that the entries in the ccsFlapTable have never been destroyed.")
_CcsCmFlapTable_Object = MibTable
ccsCmFlapTable = _CcsCmFlapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 11)
)
if mibBuilder.loadTexts:
    ccsCmFlapTable.setStatus("current")
if mibBuilder.loadTexts:
    ccsCmFlapTable.setDescription("This table keeps the records of modem state changes, so it can be used to identify the problematic cable modems. An entry per modem is added to the table automatically by the system when it detects any state changes to the modem. Therefore, it can be deleted but can not be added by the management system.")
_CcsCmFlapEntry_Object = MibTableRow
ccsCmFlapEntry = _CcsCmFlapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 11, 1)
)
ccsCmFlapEntry.setIndexNames(
    (0, "CISCO-CABLE-SPECTRUM-MIB", "ccsCmFlapDownstreamIfIndex"),
    (0, "CISCO-CABLE-SPECTRUM-MIB", "ccsCmFlapUpstreamIfIndex"),
    (0, "CISCO-CABLE-SPECTRUM-MIB", "ccsCmFlapMacAddr"),
)
if mibBuilder.loadTexts:
    ccsCmFlapEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccsCmFlapEntry.setDescription("List of attributes for an entry in the ccsCmFlapTable. An entry in this table exists for each cable modem that triggered one of our flap detectors.")
_CcsCmFlapDownstreamIfIndex_Type = InterfaceIndex
_CcsCmFlapDownstreamIfIndex_Object = MibTableColumn
ccsCmFlapDownstreamIfIndex = _CcsCmFlapDownstreamIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 11, 1, 1),
    _CcsCmFlapDownstreamIfIndex_Type()
)
ccsCmFlapDownstreamIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccsCmFlapDownstreamIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccsCmFlapDownstreamIfIndex.setDescription("The ifIndex of the Cable downstream interface whose ifType is docsCableDownstream(128).")
_CcsCmFlapUpstreamIfIndex_Type = InterfaceIndex
_CcsCmFlapUpstreamIfIndex_Object = MibTableColumn
ccsCmFlapUpstreamIfIndex = _CcsCmFlapUpstreamIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 11, 1, 2),
    _CcsCmFlapUpstreamIfIndex_Type()
)
ccsCmFlapUpstreamIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccsCmFlapUpstreamIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccsCmFlapUpstreamIfIndex.setDescription("The ifIndex of the Cable upstream interface whose ifType is docsCableUpstream(129). The CMTS detects a flapping Cable Modem from its Cable upstream interface.")
_CcsCmFlapMacAddr_Type = MacAddress
_CcsCmFlapMacAddr_Object = MibTableColumn
ccsCmFlapMacAddr = _CcsCmFlapMacAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 11, 1, 3),
    _CcsCmFlapMacAddr_Type()
)
ccsCmFlapMacAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccsCmFlapMacAddr.setStatus("current")
if mibBuilder.loadTexts:
    ccsCmFlapMacAddr.setDescription("MAC address of the Cable Modem's Cable interface which identifies a flapping Cable Modem.")
_CcsCmFlapLastFlapTime_Type = DateAndTime
_CcsCmFlapLastFlapTime_Object = MibTableColumn
ccsCmFlapLastFlapTime = _CcsCmFlapLastFlapTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 11, 1, 4),
    _CcsCmFlapLastFlapTime_Type()
)
ccsCmFlapLastFlapTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsCmFlapLastFlapTime.setStatus("current")
if mibBuilder.loadTexts:
    ccsCmFlapLastFlapTime.setDescription("The flap time is set whenever the Cable Modem triggers a flap detector.")
_CcsCmFlapCreateTime_Type = DateAndTime
_CcsCmFlapCreateTime_Object = MibTableColumn
ccsCmFlapCreateTime = _CcsCmFlapCreateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 11, 1, 5),
    _CcsCmFlapCreateTime_Type()
)
ccsCmFlapCreateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsCmFlapCreateTime.setStatus("current")
if mibBuilder.loadTexts:
    ccsCmFlapCreateTime.setDescription("The time that this entry was added to the table. If an entry is removed and then later re-added, there may be a discontinuity in the counters associated with this entry. This timestamp can be used to detect those discontinuities.")
_CcsCmFlapInsertionFailNum_Type = Unsigned32
_CcsCmFlapInsertionFailNum_Object = MibTableColumn
ccsCmFlapInsertionFailNum = _CcsCmFlapInsertionFailNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 11, 1, 6),
    _CcsCmFlapInsertionFailNum_Type()
)
ccsCmFlapInsertionFailNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsCmFlapInsertionFailNum.setStatus("current")
if mibBuilder.loadTexts:
    ccsCmFlapInsertionFailNum.setDescription("The number of times a Cable Modem registered more frequently than expected. Excessive registration is defined as the presence of a time span between two successive registration cycles which is less than a threshold span (ccsFlapInsertionTime). A Cable Modem may fail the ranging or registration process due to not being able to get an IP address. When the Cable Modem can not finish registration within the insertion time, it retries the process and sends the Initial Maintenance packet again. CMTS will receive the Initial Maintenance packet from the Cable Modem sooner than expected and the Cable Modem is considered a flapping modem. This object may indicate: Intermittent downstream sync loss, or DHCP or modem registration problems. The Flap number (ccsCmFlapTotalNum) will be incremented when this object is incremented. The value of this object can be reset to zero if this entry is removed from the table and then re-added, or if the ccsCmFlapResetNow object was set to true(1). The value of the object ccsCmFlapLastResetTime indicates the last reset time.")
_CcsCmFlapHitNum_Type = Unsigned32
_CcsCmFlapHitNum_Object = MibTableColumn
ccsCmFlapHitNum = _CcsCmFlapHitNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 11, 1, 7),
    _CcsCmFlapHitNum_Type()
)
ccsCmFlapHitNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsCmFlapHitNum.setStatus("current")
if mibBuilder.loadTexts:
    ccsCmFlapHitNum.setDescription("The number of times the CMTS receives the Ranging request from the Cable Modem. The CMTS issues a Station Maintenance transmit opportunity at a typical rate of once every 10 seconds and waits for a Ranging request from the Cable Modem. If the CMTS receives a Ranging request then the Hit number will be increased by 1 If the FlapTotal object is high, both Hit and Miss objects are high, and other statistical objects are relatively low then the flapping is probably caused by the modem going up and down. The Hit and Miss objects keep-alive polling statistics. The Hit object should be much greater than the Misses count. The value of this object can be reset to zero if this entry is removed from the table and then re-added, or if the ccsCmFlapResetNow object was set to true(1). The value of the object ccsCmFlapLastResetTime indicates the last reset time.")
_CcsCmFlapMissNum_Type = Unsigned32
_CcsCmFlapMissNum_Object = MibTableColumn
ccsCmFlapMissNum = _CcsCmFlapMissNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 11, 1, 8),
    _CcsCmFlapMissNum_Type()
)
ccsCmFlapMissNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsCmFlapMissNum.setStatus("current")
if mibBuilder.loadTexts:
    ccsCmFlapMissNum.setDescription("The number of times the CMTS misses the Ranging request from the Cable Modem. The CMTS issues a Station Maintenance packet every 10 seconds and waits for a Ranging request from the Cable Modem. If the CMTS misses a Ranging request within 25 msec then the Miss Object will be incremented. If ccsCmFlapTotalNum is high, Hit and Miss are high but ccsCmFlapPowerAdjustmentNum and ccsCmFlapInsertionFailNum are low then the flapping is probably caused by the modem going up and down. Miss object can indicate: Intermittent upstream, Laser clipping, or Noise bursts. Laser clipping can happen if the signal power is too high when the upstream electrical signal is converted to an optical signal. When it happens the more input produces less output, until finally there is no more increase in output. This phenomena is called laser clipping. The value of this object can be reset to zero if this entry is removed from the table and then re-added, or if the ccsCmFlapResetNow object was set to true(1). The value of the object ccsCmFlapLastResetTime indicates the last reset time.")
_CcsCmFlapCrcErrorNum_Type = Unsigned32
_CcsCmFlapCrcErrorNum_Object = MibTableColumn
ccsCmFlapCrcErrorNum = _CcsCmFlapCrcErrorNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 11, 1, 9),
    _CcsCmFlapCrcErrorNum_Type()
)
ccsCmFlapCrcErrorNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsCmFlapCrcErrorNum.setStatus("current")
if mibBuilder.loadTexts:
    ccsCmFlapCrcErrorNum.setDescription("The number of times the CMTS upstream receiver flagged a packet with a CRC error. If ccsCmFlapCrcErrorNum is high, it indicates the cable upstream may have high noise level. The modem may not be flapping yet but it may be a potential problem. This object can indicate: Intermittent upstream, Laser clipping, or Noise bursts. Laser clipping can happen if the signal power is too high when the upstream electrical signal is converted to an optical signal. When it happens the more input produces less output, until finally there is no more increase in output. This phenomena is called laser clipping. The value of this object can be reset to zero if this entry is removed from the table and then re-added, or if the ccsCmFlapResetNow object was set to true(1). The value of the object ccsCmFlapLastResetTime indicates the last reset time.")
_CcsCmFlapPowerAdjustmentNum_Type = Unsigned32
_CcsCmFlapPowerAdjustmentNum_Object = MibTableColumn
ccsCmFlapPowerAdjustmentNum = _CcsCmFlapPowerAdjustmentNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 11, 1, 10),
    _CcsCmFlapPowerAdjustmentNum_Type()
)
ccsCmFlapPowerAdjustmentNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsCmFlapPowerAdjustmentNum.setStatus("current")
if mibBuilder.loadTexts:
    ccsCmFlapPowerAdjustmentNum.setDescription("The number of times the Cable Modem upstream transmit power is adjusted during station maintenance. When the adjustment is greater than the power adjustment threshold the number will be incremented. The power adjustment threshold is chosen in an implementation-dependent manner The Flap number (ccsCmFlapTotalNum) will be incremented when this object is incremented. If ccsCmFlapTotalNum is high, ccsCmFlapPowerAdjustmentNum is high but the Hit and Miss are low and ccsCmFlapInsertionFailNum are low then the flapping is probably caused by an improper transmit power level setting at the modem end. This object can indicate: Amplifier degradation, Poor connections, or Wind, moisture, or temperature sensitivity. The value of this object can be reset to zero if this entry is removed from the table and then re-added, or if the ccsCmFlapResetNow object was set to true(1). The value of the object ccsCmFlapLastResetTime indicates the last reset time.")
_CcsCmFlapTotalNum_Type = Unsigned32
_CcsCmFlapTotalNum_Object = MibTableColumn
ccsCmFlapTotalNum = _CcsCmFlapTotalNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 11, 1, 11),
    _CcsCmFlapTotalNum_Type()
)
ccsCmFlapTotalNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsCmFlapTotalNum.setStatus("current")
if mibBuilder.loadTexts:
    ccsCmFlapTotalNum.setDescription("Whenever the Cable Modem passes flap detection, then the flap number is increased. There are 3 flap detectors defined: (1) When ccsCmFlapInsertionFailNum is increased the Flap number will be increased. (2) When the CMTS receives a Miss followed by a Hit then the Flap number will be increased. (3) When ccsCmFlapPowerAdjustmentNum is increased the Flap number will be increased. The value of this object can be reset to zero if this entry is removed from the table and then re-added, or if the ccsCmFlapResetNow object was set to true(1). The value of the object ccsCmFlapLastResetTime indicates the last reset time.")
_CcsCmFlapResetNow_Type = TruthValue
_CcsCmFlapResetNow_Object = MibTableColumn
ccsCmFlapResetNow = _CcsCmFlapResetNow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 11, 1, 12),
    _CcsCmFlapResetNow_Type()
)
ccsCmFlapResetNow.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccsCmFlapResetNow.setStatus("current")
if mibBuilder.loadTexts:
    ccsCmFlapResetNow.setDescription("Setting this object to true(1) will set the value of certain objects in this table to 0 and does not destroy the entry, so the ccsCmFlapCreateTime will be unchanged. Reading this object always returns false(2).")
_CcsCmFlapLastResetTime_Type = DateAndTime
_CcsCmFlapLastResetTime_Object = MibTableColumn
ccsCmFlapLastResetTime = _CcsCmFlapLastResetTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 11, 1, 13),
    _CcsCmFlapLastResetTime_Type()
)
ccsCmFlapLastResetTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsCmFlapLastResetTime.setStatus("current")
if mibBuilder.loadTexts:
    ccsCmFlapLastResetTime.setDescription("The last time that all the statistical objects of this entry are started from zero. There are several ways to restart the the statistical objects from zero. Setting the object ccsCmFlapResetNow or ccsCmFlapResetAll to true via SNMP is one way and and the other way is via command Line Interface. This timestamp can be used to know the last time the statistical objects are started from zero. The special value of all '00'Hs indicates that these statistical objects of this entry in the ccsCmFlapTable have never been reset.")
_CcsCmFlapRowStatus_Type = RowStatus
_CcsCmFlapRowStatus_Object = MibTableColumn
ccsCmFlapRowStatus = _CcsCmFlapRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 1, 11, 1, 14),
    _CcsCmFlapRowStatus_Type()
)
ccsCmFlapRowStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccsCmFlapRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccsCmFlapRowStatus.setDescription("Controls and reflects the status of rows in this table. When a cable modem triggers a flap detector, if an entry does not already exist for this cable modem, an entry will be created in this table. The new instance of this object will be set to active(1). All flapping modems have the status of active(1). Active entries are removed from the table after they have not triggered any additional flap detectors for the period of time defined in ccsFlapAging. Alternatively, setting this instance to destroy(6) will remove the entry immediately. createAndGo(4) and createAndWait(5) are not supported.")
_CcsSpectrumObjects_ObjectIdentity = ObjectIdentity
ccsSpectrumObjects = _CcsSpectrumObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 2)
)
_CcsSpectrumRequestTable_Object = MibTable
ccsSpectrumRequestTable = _CcsSpectrumRequestTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 2, 1)
)
if mibBuilder.loadTexts:
    ccsSpectrumRequestTable.setStatus("current")
if mibBuilder.loadTexts:
    ccsSpectrumRequestTable.setDescription("This table contains the spectrum data requests. There are two types of request: background noise and SNR. Refer to ccsSpectrumRequestIfIndex and ccsSpectrumRequestMacAddr DESCRIPTIONS on how the type of request is determined.")
_CcsSpectrumRequestEntry_Object = MibTableRow
ccsSpectrumRequestEntry = _CcsSpectrumRequestEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 2, 1, 1)
)
ccsSpectrumRequestEntry.setIndexNames(
    (0, "CISCO-CABLE-SPECTRUM-MIB", "ccsSpectrumRequestIndex"),
)
if mibBuilder.loadTexts:
    ccsSpectrumRequestEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccsSpectrumRequestEntry.setDescription("Information about a spectrum data request. The management system uses ccsSpectrumRequestStatus to control entry modification, creation, and deletion. Setting ccsSpectrumRequestEntry to 'destroy' causes entry and its associated data (example: ccsSpectrumDataEntry) to be cleaned up properly. It is suggested the entry to be set to 'destroy' when the row is no longer in use.")


class _CcsSpectrumRequestIndex_Type(Integer32):
    """Custom type ccsSpectrumRequestIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CcsSpectrumRequestIndex_Type.__name__ = "Integer32"
_CcsSpectrumRequestIndex_Object = MibTableColumn
ccsSpectrumRequestIndex = _CcsSpectrumRequestIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 2, 1, 1, 1),
    _CcsSpectrumRequestIndex_Type()
)
ccsSpectrumRequestIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccsSpectrumRequestIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccsSpectrumRequestIndex.setDescription("An arbitrary integer to uniquely identify the entry.")
_CcsSpectrumRequestIfIndex_Type = InterfaceIndexOrZero
_CcsSpectrumRequestIfIndex_Object = MibTableColumn
ccsSpectrumRequestIfIndex = _CcsSpectrumRequestIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 2, 1, 1, 2),
    _CcsSpectrumRequestIfIndex_Type()
)
ccsSpectrumRequestIfIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccsSpectrumRequestIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccsSpectrumRequestIfIndex.setDescription("The ifIndex of a docsCableUpstream(129) interface. The background noise measurement is requested when ccsSpectrumRequestIfIndex is specified. The receiving power measurement is requested when ccsSpectrumRequestMacAddr is specified; In this case, ccsSpectrumRequestIfIndex is the ifIndex of the remote CM's upstream.")


class _CcsSpectrumRequestMacAddr_Type(MacAddress):
    """Custom type ccsSpectrumRequestMacAddr based on MacAddress"""
    defaultHexValue = "000000000000"


_CcsSpectrumRequestMacAddr_Type.__name__ = "MacAddress"
_CcsSpectrumRequestMacAddr_Object = MibTableColumn
ccsSpectrumRequestMacAddr = _CcsSpectrumRequestMacAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 2, 1, 1, 3),
    _CcsSpectrumRequestMacAddr_Type()
)
ccsSpectrumRequestMacAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccsSpectrumRequestMacAddr.setStatus("current")
if mibBuilder.loadTexts:
    ccsSpectrumRequestMacAddr.setDescription("A MAC address that identifies a remote CM. The default value of 0000.0000.0000 indicates that the background noise will be measured for the upstream. In this case, ccsSpectrumRequestIfIndex must be specified. Other values indicate that the receiving power test is requested for the ccsSpectrumRequestMacAddr with CM signals.")


class _CcsSpectrumRequestLowFreq_Type(CCSFrequency):
    """Custom type ccsSpectrumRequestLowFreq based on CCSFrequency"""
    defaultValue = 5000


_CcsSpectrumRequestLowFreq_Type.__name__ = "CCSFrequency"
_CcsSpectrumRequestLowFreq_Object = MibTableColumn
ccsSpectrumRequestLowFreq = _CcsSpectrumRequestLowFreq_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 2, 1, 1, 4),
    _CcsSpectrumRequestLowFreq_Type()
)
ccsSpectrumRequestLowFreq.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccsSpectrumRequestLowFreq.setStatus("current")
if mibBuilder.loadTexts:
    ccsSpectrumRequestLowFreq.setUnits("KHz")
if mibBuilder.loadTexts:
    ccsSpectrumRequestLowFreq.setDescription("Start of frequency range. The ccsSpectrumRequestLowFreq is adjusted slightly to accurately represent the actual starting point of the frequency range. The adjustment is done as follows: aFactor = (center frequency - ccsSpectrumRequestLowFreq)/12K ccsSpectrumRequestLowFreq = center frequency - (aFactor * 12K) where 12K is the FFT's bin size.")


class _CcsSpectrumRequestUpperFreq_Type(CCSFrequency):
    """Custom type ccsSpectrumRequestUpperFreq based on CCSFrequency"""
    defaultValue = 42000


_CcsSpectrumRequestUpperFreq_Type.__name__ = "CCSFrequency"
_CcsSpectrumRequestUpperFreq_Object = MibTableColumn
ccsSpectrumRequestUpperFreq = _CcsSpectrumRequestUpperFreq_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 2, 1, 1, 5),
    _CcsSpectrumRequestUpperFreq_Type()
)
ccsSpectrumRequestUpperFreq.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccsSpectrumRequestUpperFreq.setStatus("current")
if mibBuilder.loadTexts:
    ccsSpectrumRequestUpperFreq.setUnits("KHz")
if mibBuilder.loadTexts:
    ccsSpectrumRequestUpperFreq.setDescription("End of frequency range. With the adjustment done to the ccsSpectrumRequestLowFreq, ccsSpectrumRequestUpperFreq will also be adjusted to the last frequency within the specified range divisible by the bin size. Refer to the ccsSpectrumRequestLowFreq DESCRIPTION for the adjustment calculation.")


class _CcsSpectrumRequestResolution_Type(Integer32):
    """Custom type ccsSpectrumRequestResolution based on Integer32"""
    defaultValue = 60

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(12, 37000),
    )


_CcsSpectrumRequestResolution_Type.__name__ = "Integer32"
_CcsSpectrumRequestResolution_Object = MibTableColumn
ccsSpectrumRequestResolution = _CcsSpectrumRequestResolution_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 2, 1, 1, 6),
    _CcsSpectrumRequestResolution_Type()
)
ccsSpectrumRequestResolution.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccsSpectrumRequestResolution.setStatus("current")
if mibBuilder.loadTexts:
    ccsSpectrumRequestResolution.setUnits("KHz")
if mibBuilder.loadTexts:
    ccsSpectrumRequestResolution.setDescription("A span between two frequencies. ccsSpectrumRequestResolution dictates the amount of receiving power data to be returned in ccsSpectrumDataTable. The finer the resolution, the more data returned. ccsSpectrumRequestResolution is adjusted to a value which is divisible by FFT's 12KHz bin size.")


class _CcsSpectrumRequestOperation_Type(CCSRequestOperation):
    """Custom type ccsSpectrumRequestOperation based on CCSRequestOperation"""
    defaultValue = 0


_CcsSpectrumRequestOperation_Type.__name__ = "CCSRequestOperation"
_CcsSpectrumRequestOperation_Object = MibTableColumn
ccsSpectrumRequestOperation = _CcsSpectrumRequestOperation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 2, 1, 1, 7),
    _CcsSpectrumRequestOperation_Type()
)
ccsSpectrumRequestOperation.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccsSpectrumRequestOperation.setStatus("current")
if mibBuilder.loadTexts:
    ccsSpectrumRequestOperation.setDescription("The control that allows 'start' or 'abort' of the test. Since there is only 1 FFT engine running on the CMTS, 'start' changes ccsSpectrumRequestOperState to 'pending' state if the FFT is busy; Otherwise, it changes ccsSpectrumRequestOperState to 'running'. 'abort' changes ccsSpectrumRequestOperState to 'aborted' state. 'abort' is only allowed when ccsSpectrumRequestOperState is in 'pending' state. Only 'start' when request is to be started and 'abort' when request is to be aborted can be set by the user. It is set to 'none' only on completion of the request by the FFT engine. Note: The SNMP SET is rejected if ccsSpectrumRequestStatus is not 'active'.")
_CcsSpectrumRequestOperState_Type = CCSRequestOperState
_CcsSpectrumRequestOperState_Object = MibTableColumn
ccsSpectrumRequestOperState = _CcsSpectrumRequestOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 2, 1, 1, 8),
    _CcsSpectrumRequestOperState_Type()
)
ccsSpectrumRequestOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsSpectrumRequestOperState.setStatus("current")
if mibBuilder.loadTexts:
    ccsSpectrumRequestOperState.setDescription("The operational state of the test. ccsSpectrumRequestIfIndex, ccsSpectrumRequestMacAddr, ccsSpectrumRequestUpperFreq, ccsSpectrumRequestLowFreq and ccsSpectrumRequestResolution cannot be changed when CCSRequestOperState is in the 'running' state. For a detailed description, see the CCSRequestOperState DESCRIPTION.")
_CcsSpectrumRequestStartTime_Type = TimeStamp
_CcsSpectrumRequestStartTime_Object = MibTableColumn
ccsSpectrumRequestStartTime = _CcsSpectrumRequestStartTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 2, 1, 1, 9),
    _CcsSpectrumRequestStartTime_Type()
)
ccsSpectrumRequestStartTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsSpectrumRequestStartTime.setStatus("current")
if mibBuilder.loadTexts:
    ccsSpectrumRequestStartTime.setDescription("The value of sysUpTime when the spectrum measurement operation starts.")
_CcsSpectrumRequestStoppedTime_Type = TimeStamp
_CcsSpectrumRequestStoppedTime_Object = MibTableColumn
ccsSpectrumRequestStoppedTime = _CcsSpectrumRequestStoppedTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 2, 1, 1, 10),
    _CcsSpectrumRequestStoppedTime_Type()
)
ccsSpectrumRequestStoppedTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsSpectrumRequestStoppedTime.setStatus("current")
if mibBuilder.loadTexts:
    ccsSpectrumRequestStoppedTime.setDescription("The value of sysUpTime when the spectrum measurement operation stops.")
_CcsSpectrumRequestStatus_Type = RowStatus
_CcsSpectrumRequestStatus_Object = MibTableColumn
ccsSpectrumRequestStatus = _CcsSpectrumRequestStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 2, 1, 1, 11),
    _CcsSpectrumRequestStatus_Type()
)
ccsSpectrumRequestStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccsSpectrumRequestStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccsSpectrumRequestStatus.setDescription("The control that allows modification, creation, and deletion of entries. For detailed rules, see the ccsSpectrumRequestEntry DESCRIPTION.")
_CcsSpectrumDataTable_Object = MibTable
ccsSpectrumDataTable = _CcsSpectrumDataTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 2, 2)
)
if mibBuilder.loadTexts:
    ccsSpectrumDataTable.setStatus("current")
if mibBuilder.loadTexts:
    ccsSpectrumDataTable.setDescription("This table contains the receiving power or background noise measurement based on the criteria that is set in the ccsSpectrumRequestEntry.")
_CcsSpectrumDataEntry_Object = MibTableRow
ccsSpectrumDataEntry = _CcsSpectrumDataEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 2, 2, 1)
)
ccsSpectrumDataEntry.setIndexNames(
    (0, "CISCO-CABLE-SPECTRUM-MIB", "ccsSpectrumRequestIndex"),
    (0, "CISCO-CABLE-SPECTRUM-MIB", "ccsSpectrumDataFreq"),
)
if mibBuilder.loadTexts:
    ccsSpectrumDataEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccsSpectrumDataEntry.setDescription("Information about the receiving power or background noise measured at a particular frequency for the ccsSpectrumRequestEntry.")
_CcsSpectrumDataFreq_Type = CCSMeasuredFrequency
_CcsSpectrumDataFreq_Object = MibTableColumn
ccsSpectrumDataFreq = _CcsSpectrumDataFreq_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 2, 2, 1, 1),
    _CcsSpectrumDataFreq_Type()
)
ccsSpectrumDataFreq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsSpectrumDataFreq.setStatus("current")
if mibBuilder.loadTexts:
    ccsSpectrumDataFreq.setUnits("KHz")
if mibBuilder.loadTexts:
    ccsSpectrumDataFreq.setDescription("ccsSpectrumDataPower measurement frequency. Due to the adjustment calculation the starting frequency range for the actual measured frequency if off comparing to the configured frequency. Refer to ccsSpectrumRequestLowFreq DESCRIPTIONS for the adjustment calculation.")


class _CcsSpectrumDataPower_Type(Integer32):
    """Custom type ccsSpectrumDataPower based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-50, 50),
    )


_CcsSpectrumDataPower_Type.__name__ = "Integer32"
_CcsSpectrumDataPower_Object = MibTableColumn
ccsSpectrumDataPower = _CcsSpectrumDataPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 2, 2, 1, 2),
    _CcsSpectrumDataPower_Type()
)
ccsSpectrumDataPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsSpectrumDataPower.setStatus("current")
if mibBuilder.loadTexts:
    ccsSpectrumDataPower.setUnits("dBmV")
if mibBuilder.loadTexts:
    ccsSpectrumDataPower.setDescription("The receiving power measured at the ccsSpectrumDataFreq.")
_CcsSNRRequestTable_Object = MibTable
ccsSNRRequestTable = _CcsSNRRequestTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 2, 3)
)
if mibBuilder.loadTexts:
    ccsSNRRequestTable.setStatus("current")
if mibBuilder.loadTexts:
    ccsSNRRequestTable.setDescription("A table of CNR requests.")
_CcsSNRRequestEntry_Object = MibTableRow
ccsSNRRequestEntry = _CcsSNRRequestEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 2, 3, 1)
)
ccsSNRRequestEntry.setIndexNames(
    (0, "CISCO-CABLE-SPECTRUM-MIB", "ccsSNRRequestIndex"),
)
if mibBuilder.loadTexts:
    ccsSNRRequestEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccsSNRRequestEntry.setDescription("Information about an CNR request. The management system uses ccsSNRRequestStatus to control entry modification, creation, and deletion.")


class _CcsSNRRequestIndex_Type(Integer32):
    """Custom type ccsSNRRequestIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CcsSNRRequestIndex_Type.__name__ = "Integer32"
_CcsSNRRequestIndex_Object = MibTableColumn
ccsSNRRequestIndex = _CcsSNRRequestIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 2, 3, 1, 1),
    _CcsSNRRequestIndex_Type()
)
ccsSNRRequestIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccsSNRRequestIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccsSNRRequestIndex.setDescription("An arbitrary integer to uniquely identify this entry.")
_CcsSNRRequestMacAddr_Type = MacAddress
_CcsSNRRequestMacAddr_Object = MibTableColumn
ccsSNRRequestMacAddr = _CcsSNRRequestMacAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 2, 3, 1, 2),
    _CcsSNRRequestMacAddr_Type()
)
ccsSNRRequestMacAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccsSNRRequestMacAddr.setStatus("current")
if mibBuilder.loadTexts:
    ccsSNRRequestMacAddr.setDescription("A MAC address that identifies the remote online CM that the CNR measurement operation is being performed on.")


class _CcsSNRRequestSNR_Type(Integer32):
    """Custom type ccsSNRRequestSNR based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-100, 100),
    )


_CcsSNRRequestSNR_Type.__name__ = "Integer32"
_CcsSNRRequestSNR_Object = MibTableColumn
ccsSNRRequestSNR = _CcsSNRRequestSNR_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 2, 3, 1, 3),
    _CcsSNRRequestSNR_Type()
)
ccsSNRRequestSNR.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsSNRRequestSNR.setStatus("current")
if mibBuilder.loadTexts:
    ccsSNRRequestSNR.setUnits("dB")
if mibBuilder.loadTexts:
    ccsSNRRequestSNR.setDescription("A snap shot of the CNR value that is measured over the in-use band frequency. The ccsSNRRequestSNR is set to 0 when ccsSNRRequestOperState is in the 'running' state.")


class _CcsSNRRequestOperation_Type(CCSRequestOperation):
    """Custom type ccsSNRRequestOperation based on CCSRequestOperation"""
    defaultValue = 0


_CcsSNRRequestOperation_Type.__name__ = "CCSRequestOperation"
_CcsSNRRequestOperation_Object = MibTableColumn
ccsSNRRequestOperation = _CcsSNRRequestOperation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 2, 3, 1, 4),
    _CcsSNRRequestOperation_Type()
)
ccsSNRRequestOperation.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccsSNRRequestOperation.setStatus("current")
if mibBuilder.loadTexts:
    ccsSNRRequestOperation.setDescription("The control that allows start or abort of the test. Since there is only 1 FFT engine running on the CMTS, 'start' changes ccsSNRRequestOperState to 'pending' state if the FFT is busy; Otherwise, it changes ccsSNRRequestOperState to 'running'. 'abort' changes ccsSNRRequestOperState to 'aborted' state. Only 'start' when request is to be started and 'abort' when request is to be aborted can be set by the user. It is set to 'none' only on completion of the request by the FFT engine.")
_CcsSNRRequestOperState_Type = CCSRequestOperState
_CcsSNRRequestOperState_Object = MibTableColumn
ccsSNRRequestOperState = _CcsSNRRequestOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 2, 3, 1, 5),
    _CcsSNRRequestOperState_Type()
)
ccsSNRRequestOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsSNRRequestOperState.setStatus("current")
if mibBuilder.loadTexts:
    ccsSNRRequestOperState.setDescription("The operational state of the test. ccsSNRRequestMacAddr, cannot be changed when the ccsSNRRequestOperState is in the 'running' state.")
_CcsSNRRequestStartTime_Type = TimeStamp
_CcsSNRRequestStartTime_Object = MibTableColumn
ccsSNRRequestStartTime = _CcsSNRRequestStartTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 2, 3, 1, 6),
    _CcsSNRRequestStartTime_Type()
)
ccsSNRRequestStartTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsSNRRequestStartTime.setStatus("current")
if mibBuilder.loadTexts:
    ccsSNRRequestStartTime.setDescription("The value of sysUpTime when the CNR measurement operation starts.")
_CcsSNRRequestStoppedTime_Type = TimeStamp
_CcsSNRRequestStoppedTime_Object = MibTableColumn
ccsSNRRequestStoppedTime = _CcsSNRRequestStoppedTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 2, 3, 1, 7),
    _CcsSNRRequestStoppedTime_Type()
)
ccsSNRRequestStoppedTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsSNRRequestStoppedTime.setStatus("current")
if mibBuilder.loadTexts:
    ccsSNRRequestStoppedTime.setDescription("The value of sysUpTime when the CNR measurement operation stops.")
_CcsSNRRequestStatus_Type = RowStatus
_CcsSNRRequestStatus_Object = MibTableColumn
ccsSNRRequestStatus = _CcsSNRRequestStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 2, 3, 1, 8),
    _CcsSNRRequestStatus_Type()
)
ccsSNRRequestStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccsSNRRequestStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccsSNRRequestStatus.setDescription("The control that allows modification, creation, and deletion of entries. For detailed rules see the ccsSpectrumRequestEntry DESCRIPTION.")
_CcsUpInSpecGroupTable_Object = MibTable
ccsUpInSpecGroupTable = _CcsUpInSpecGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 2, 4)
)
if mibBuilder.loadTexts:
    ccsUpInSpecGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    ccsUpInSpecGroupTable.setDescription("This table contains the cable upstream interfaces assigned to a spectrum group. A spectrum group contains one or more fixed frequencies or frequency bands which can be assigned to cable upstream interfaces in the spectrum group.")
_CcsUpInSpecGroupEntry_Object = MibTableRow
ccsUpInSpecGroupEntry = _CcsUpInSpecGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 2, 4, 1)
)
ccsUpInSpecGroupEntry.setIndexNames(
    (0, "CISCO-CABLE-SPECTRUM-MIB", "ccsSpecGroupNumber"),
    (0, "CISCO-CABLE-SPECTRUM-MIB", "ccsSpecGroupUpstreamIfIndex"),
)
if mibBuilder.loadTexts:
    ccsUpInSpecGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccsUpInSpecGroupEntry.setDescription("An entry in ccsUpInSpecGroupTable table. Each entry represents a cable upstream interface assigned to a spectrum group.")


class _CcsSpecGroupNumber_Type(Unsigned32):
    """Custom type ccsSpecGroupNumber based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CcsSpecGroupNumber_Type.__name__ = "Unsigned32"
_CcsSpecGroupNumber_Object = MibTableColumn
ccsSpecGroupNumber = _CcsSpecGroupNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 2, 4, 1, 1),
    _CcsSpecGroupNumber_Type()
)
ccsSpecGroupNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccsSpecGroupNumber.setStatus("current")
if mibBuilder.loadTexts:
    ccsSpecGroupNumber.setDescription("The spectrum group number. The value of the object is same as the value of ccsUpSpecMgmtSpecGroup object except value 0.")
_CcsSpecGroupUpstreamIfIndex_Type = InterfaceIndex
_CcsSpecGroupUpstreamIfIndex_Object = MibTableColumn
ccsSpecGroupUpstreamIfIndex = _CcsSpecGroupUpstreamIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 2, 4, 1, 2),
    _CcsSpecGroupUpstreamIfIndex_Type()
)
ccsSpecGroupUpstreamIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccsSpecGroupUpstreamIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccsSpecGroupUpstreamIfIndex.setDescription("The ifIndex of the Cable upstream interface belonging to this Spectrum Group. The value of the corresponding instance of ifType is 'docsCableUpstream(129)'.")
_CcsSpecGroupUpstreamStorage_Type = StorageType
_CcsSpecGroupUpstreamStorage_Object = MibTableColumn
ccsSpecGroupUpstreamStorage = _CcsSpecGroupUpstreamStorage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 2, 4, 1, 3),
    _CcsSpecGroupUpstreamStorage_Type()
)
ccsSpecGroupUpstreamStorage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccsSpecGroupUpstreamStorage.setStatus("current")
if mibBuilder.loadTexts:
    ccsSpecGroupUpstreamStorage.setDescription("The storage type for this conceptual row.")
_CcsSpecGroupUpstreamRowStatus_Type = RowStatus
_CcsSpecGroupUpstreamRowStatus_Object = MibTableColumn
ccsSpecGroupUpstreamRowStatus = _CcsSpecGroupUpstreamRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 2, 4, 1, 4),
    _CcsSpecGroupUpstreamRowStatus_Type()
)
ccsSpecGroupUpstreamRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccsSpecGroupUpstreamRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccsSpecGroupUpstreamRowStatus.setDescription("The status for this conceptual row. This object is used for creating/deleting entries in ccsUpInSpecGroupTable.")
_CcsUpInFiberNodeTable_Object = MibTable
ccsUpInFiberNodeTable = _CcsUpInFiberNodeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 2, 5)
)
if mibBuilder.loadTexts:
    ccsUpInFiberNodeTable.setStatus("current")
if mibBuilder.loadTexts:
    ccsUpInFiberNodeTable.setDescription("This table contains the cable upstream interfaces in a fiber-node.Each fiber-node uniquely represents an RF domain.Cable upstream interfaces in the same fiber-node are physically combined together into the same RF domain.")
_CcsUpInFiberNodeEntry_Object = MibTableRow
ccsUpInFiberNodeEntry = _CcsUpInFiberNodeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 2, 5, 1)
)
ccsUpInFiberNodeEntry.setIndexNames(
    (0, "CISCO-CABLE-SPECTRUM-MIB", "ccsFiberNodeNumber"),
    (0, "CISCO-CABLE-SPECTRUM-MIB", "ccsFiberNodeUpstreamIfIndex"),
)
if mibBuilder.loadTexts:
    ccsUpInFiberNodeEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccsUpInFiberNodeEntry.setDescription("An entry in ccsUpInFiberNodeTable. Each entry represents a cable upstream interface assigned to a fiber-node.")


class _CcsFiberNodeNumber_Type(Unsigned32):
    """Custom type ccsFiberNodeNumber based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CcsFiberNodeNumber_Type.__name__ = "Unsigned32"
_CcsFiberNodeNumber_Object = MibTableColumn
ccsFiberNodeNumber = _CcsFiberNodeNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 2, 5, 1, 1),
    _CcsFiberNodeNumber_Type()
)
ccsFiberNodeNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccsFiberNodeNumber.setStatus("current")
if mibBuilder.loadTexts:
    ccsFiberNodeNumber.setDescription("The fiber-node number. The value of the object is same as the value of ccsUpSpecMgmtSharedSpectrum except value 0.")
_CcsFiberNodeUpstreamIfIndex_Type = InterfaceIndex
_CcsFiberNodeUpstreamIfIndex_Object = MibTableColumn
ccsFiberNodeUpstreamIfIndex = _CcsFiberNodeUpstreamIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 2, 5, 1, 2),
    _CcsFiberNodeUpstreamIfIndex_Type()
)
ccsFiberNodeUpstreamIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccsFiberNodeUpstreamIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccsFiberNodeUpstreamIfIndex.setDescription("The ifIndex of the Cable upstream interface belonging to this Spectrum Group. The value of the corresponding instance of ifType is 'docsCableUpstream(129)'.")
_CcsFiberNodeUpstreamStorage_Type = StorageType
_CcsFiberNodeUpstreamStorage_Object = MibTableColumn
ccsFiberNodeUpstreamStorage = _CcsFiberNodeUpstreamStorage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 2, 5, 1, 3),
    _CcsFiberNodeUpstreamStorage_Type()
)
ccsFiberNodeUpstreamStorage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccsFiberNodeUpstreamStorage.setStatus("current")
if mibBuilder.loadTexts:
    ccsFiberNodeUpstreamStorage.setDescription("The storage type for this conceptual row.")
_CcsFiberNodeUpstreamRowStatus_Type = RowStatus
_CcsFiberNodeUpstreamRowStatus_Object = MibTableColumn
ccsFiberNodeUpstreamRowStatus = _CcsFiberNodeUpstreamRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 2, 5, 1, 4),
    _CcsFiberNodeUpstreamRowStatus_Type()
)
ccsFiberNodeUpstreamRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccsFiberNodeUpstreamRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccsFiberNodeUpstreamRowStatus.setDescription("The status for this conceptual row. This object is used for creating/deleting entries in ccsUpInFiberNodeTable.")
_CcsConfigObjects_ObjectIdentity = ObjectIdentity
ccsConfigObjects = _CcsConfigObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 3)
)
_CcsUpSpecMgmtTable_Object = MibTable
ccsUpSpecMgmtTable = _CcsUpSpecMgmtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 3, 1)
)
if mibBuilder.loadTexts:
    ccsUpSpecMgmtTable.setStatus("current")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtTable.setDescription("This table contains the attributes of the cable upstream interfaces, ifType of docsCableUpstream(129), to be used for improving performance and proactive hopping. Proactive hopping is achieved by setting the SNR polling period over the in-use band without CM signals.")
_CcsUpSpecMgmtEntry_Object = MibTableRow
ccsUpSpecMgmtEntry = _CcsUpSpecMgmtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 3, 1, 1)
)
ccsUpSpecMgmtEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    ccsUpSpecMgmtEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtEntry.setDescription("Upstream interface's spectrum management information.")


class _CcsUpSpecMgmtHopPriority_Type(Integer32):
    """Custom type ccsUpSpecMgmtHopPriority based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("frqModChannel", 0),
          ("frqChannelMod", 1),
          ("modFrqChannel", 2),
          ("modChannelFrq", 3),
          ("channelFrqMod", 4),
          ("channelModFrq", 5))
    )


_CcsUpSpecMgmtHopPriority_Type.__name__ = "Integer32"
_CcsUpSpecMgmtHopPriority_Object = MibTableColumn
ccsUpSpecMgmtHopPriority = _CcsUpSpecMgmtHopPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 3, 1, 1, 1),
    _CcsUpSpecMgmtHopPriority_Type()
)
ccsUpSpecMgmtHopPriority.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtHopPriority.setStatus("current")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtHopPriority.setDescription("A preference priority for changing the frequency, modulation, or channel width supporting the automatic switching of the modulation scheme when the channel becomes noisy. The default priority is frequency, modulation, and channel width. With the default preference, the frequency is changed if there is a clean band available. If there's no clean band available, the modulation is changed. And if the clean band is still not available, the bandwidth is reduced until an acceptable band is found or a minimum bandwidth of 200KHz.")


class _CcsUpSpecMgmtSnrThres1_Type(Integer32):
    """Custom type ccsUpSpecMgmtSnrThres1 based on Integer32"""
    defaultValue = 25

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(5, 35),
    )


_CcsUpSpecMgmtSnrThres1_Type.__name__ = "Integer32"
_CcsUpSpecMgmtSnrThres1_Object = MibTableColumn
ccsUpSpecMgmtSnrThres1 = _CcsUpSpecMgmtSnrThres1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 3, 1, 1, 2),
    _CcsUpSpecMgmtSnrThres1_Type()
)
ccsUpSpecMgmtSnrThres1.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtSnrThres1.setStatus("current")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtSnrThres1.setUnits("dB")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtSnrThres1.setDescription("The Signal to Noise (SNR) threshold. This object is applicable for modulation profile 1. When the CMTS detects that the SNR goes lower than ccsUpSpecMgmtSnrThres1, it switches to profile 2. Therefore, ccsUpSpecMgmtSnrThres1 should be larger than ccsUpSpecMgmtSnrThres2. A value 0 indicates to bypass the threshold check.")


class _CcsUpSpecMgmtSnrThres2_Type(Integer32):
    """Custom type ccsUpSpecMgmtSnrThres2 based on Integer32"""
    defaultValue = 15

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(5, 35),
    )


_CcsUpSpecMgmtSnrThres2_Type.__name__ = "Integer32"
_CcsUpSpecMgmtSnrThres2_Object = MibTableColumn
ccsUpSpecMgmtSnrThres2 = _CcsUpSpecMgmtSnrThres2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 3, 1, 1, 3),
    _CcsUpSpecMgmtSnrThres2_Type()
)
ccsUpSpecMgmtSnrThres2.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtSnrThres2.setStatus("current")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtSnrThres2.setUnits("dB")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtSnrThres2.setDescription("The Signal to Noise (SNR) threshold. This object is applicable for modulation profile 2. Refer to ccsUpSpecMgmtCriteria on how ccsUpSpecMgmtSnrThres2 can trigger a change in frequency, modulation or channel width. A value 0 indicates to bypass the threshold check. Note: The SNMP SET is rejected if both ccsUpSpecMgmtSnrThres1, ccsUpSpecMgmtSnrThres2 are non-zero and ccsUpSpecMgmtSnrThres2 is higher than ccsUpSpecMgmtSnrThres1.")


class _CcsUpSpecMgmtFecCorrectThres1_Type(Integer32):
    """Custom type ccsUpSpecMgmtFecCorrectThres1 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1, 30),
    )


_CcsUpSpecMgmtFecCorrectThres1_Type.__name__ = "Integer32"
_CcsUpSpecMgmtFecCorrectThres1_Object = MibTableColumn
ccsUpSpecMgmtFecCorrectThres1 = _CcsUpSpecMgmtFecCorrectThres1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 3, 1, 1, 4),
    _CcsUpSpecMgmtFecCorrectThres1_Type()
)
ccsUpSpecMgmtFecCorrectThres1.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtFecCorrectThres1.setStatus("current")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtFecCorrectThres1.setDescription("The Forward Error Correction (FEC) correctable count threshold. This object is applicable for profile 1. A value 0 indicates to bypass the threshold check. When CMTS detects that FEC correctable count goes higher than ccsUpSpecMgmtFecCorrectThres1, it switch to Profile 2. Therefore, ccsUpSpecMgmtFecCorrectThres1 should be smaller than ccsUpSpecMgmtFecCorrectThres2.")


class _CcsUpSpecMgmtFecCorrectThres2_Type(Integer32):
    """Custom type ccsUpSpecMgmtFecCorrectThres2 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 20),
    )


_CcsUpSpecMgmtFecCorrectThres2_Type.__name__ = "Integer32"
_CcsUpSpecMgmtFecCorrectThres2_Object = MibTableColumn
ccsUpSpecMgmtFecCorrectThres2 = _CcsUpSpecMgmtFecCorrectThres2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 3, 1, 1, 5),
    _CcsUpSpecMgmtFecCorrectThres2_Type()
)
ccsUpSpecMgmtFecCorrectThres2.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtFecCorrectThres2.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtFecCorrectThres2.setDescription("The FEC correctable count threshold. This object is applicable for profile 2. When CMTS detects that FEC correctable count goes higher than ccsUpSpecMgmtFecCorrectThres2, modulation change can occur, depending on the type of ccsUpSpecMgmtHopPriority. Note: SNMP SET will be rejected if ccsUpSpecMgmtFecCorrectThres2 is lower than ccsUpSpecMgmtFecCorrectThres1.")


class _CcsUpSpecMgmtFecUnCorrectThres1_Type(Integer32):
    """Custom type ccsUpSpecMgmtFecUnCorrectThres1 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1, 30),
    )


_CcsUpSpecMgmtFecUnCorrectThres1_Type.__name__ = "Integer32"
_CcsUpSpecMgmtFecUnCorrectThres1_Object = MibTableColumn
ccsUpSpecMgmtFecUnCorrectThres1 = _CcsUpSpecMgmtFecUnCorrectThres1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 3, 1, 1, 6),
    _CcsUpSpecMgmtFecUnCorrectThres1_Type()
)
ccsUpSpecMgmtFecUnCorrectThres1.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtFecUnCorrectThres1.setStatus("current")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtFecUnCorrectThres1.setDescription("The FEC uncorrectable count threshold. This object is applicable for modulation profile 1. A value 0 indicates to bypass the threshold check. When CMTS detects that FEC uncorrectable count goes higher than ccsUpSpecMgmtFecUnCorrectThres1, it switches to Profile 2. Therefore, ccsUpSpecMgmtFecUnCorrectThres1 should be smaller than ccsUpSpecMgmtFecUnCorrectThres2.")


class _CcsUpSpecMgmtFecUnCorrectThres2_Type(Integer32):
    """Custom type ccsUpSpecMgmtFecUnCorrectThres2 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1, 30),
    )


_CcsUpSpecMgmtFecUnCorrectThres2_Type.__name__ = "Integer32"
_CcsUpSpecMgmtFecUnCorrectThres2_Object = MibTableColumn
ccsUpSpecMgmtFecUnCorrectThres2 = _CcsUpSpecMgmtFecUnCorrectThres2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 3, 1, 1, 7),
    _CcsUpSpecMgmtFecUnCorrectThres2_Type()
)
ccsUpSpecMgmtFecUnCorrectThres2.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtFecUnCorrectThres2.setStatus("current")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtFecUnCorrectThres2.setDescription("The FEC uncorrectable count threshold. This object is applicable for modulation profile 2. A value 0 indicates to bypass the threshold check. Refer to ccsUpSpecMgmtCriteria on how ccsUpSpecMgmtFecUnCorrectThres2 can trigger a change in frequency, modulation or channel width. Note: SNMP SET is rejected if ccsUpSpecMgmtFecUnCorrectThres2 is lower than ccsUpSpecMgmtFecUnCorrectThres1.")


class _CcsUpSpecMgmtSnrPollPeriod_Type(Integer32):
    """Custom type ccsUpSpecMgmtSnrPollPeriod based on Integer32"""
    defaultValue = 500

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(500, 25000),
    )


_CcsUpSpecMgmtSnrPollPeriod_Type.__name__ = "Integer32"
_CcsUpSpecMgmtSnrPollPeriod_Object = MibTableColumn
ccsUpSpecMgmtSnrPollPeriod = _CcsUpSpecMgmtSnrPollPeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 3, 1, 1, 8),
    _CcsUpSpecMgmtSnrPollPeriod_Type()
)
ccsUpSpecMgmtSnrPollPeriod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtSnrPollPeriod.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtSnrPollPeriod.setUnits("msec")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtSnrPollPeriod.setDescription("A period between SNR pollings. The SNR is collected from the Fast Fourier Transform (FFT) measurement over the in-use band when there is no CM signals. When the CMTS detects that SNR doesn't meet ccsUpSpecMgmtSnrThres1 or ccsUpSpecMgmtSnrThres2, a possible hopping occurs, depending on the type of ccsUpSpecMgmtHopPriority.")


class _CcsUpSpecMgmtHopCondition_Type(Integer32):
    """Custom type ccsUpSpecMgmtHopCondition based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("snr", 0),
          ("stationMaintainenceMiss", 1),
          ("others", 2))
    )


_CcsUpSpecMgmtHopCondition_Type.__name__ = "Integer32"
_CcsUpSpecMgmtHopCondition_Object = MibTableColumn
ccsUpSpecMgmtHopCondition = _CcsUpSpecMgmtHopCondition_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 3, 1, 1, 9),
    _CcsUpSpecMgmtHopCondition_Type()
)
ccsUpSpecMgmtHopCondition.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtHopCondition.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtHopCondition.setDescription("A condition that triggers hopping. The SNR condition occurs when SNR does not meet the ccsUpSpecMgmtSnrThres1 or ccsUpSpecMgmtSnrThres2. The stationMaintainenceMiss condition occurs when the percentage of offline CMs is reached.")


class _CcsUpSpecMgmtFromCenterFreq_Type(Unsigned32):
    """Custom type ccsUpSpecMgmtFromCenterFreq based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(5000, 65000),
    )


_CcsUpSpecMgmtFromCenterFreq_Type.__name__ = "Unsigned32"
_CcsUpSpecMgmtFromCenterFreq_Object = MibTableColumn
ccsUpSpecMgmtFromCenterFreq = _CcsUpSpecMgmtFromCenterFreq_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 3, 1, 1, 10),
    _CcsUpSpecMgmtFromCenterFreq_Type()
)
ccsUpSpecMgmtFromCenterFreq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtFromCenterFreq.setStatus("current")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtFromCenterFreq.setUnits("KHz")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtFromCenterFreq.setDescription("Center frequency before hopping occurs. A value 0 indicates that the interface has no frequency assigned.")


class _CcsUpSpecMgmtToCenterFreq_Type(Unsigned32):
    """Custom type ccsUpSpecMgmtToCenterFreq based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(5000, 65000),
    )


_CcsUpSpecMgmtToCenterFreq_Type.__name__ = "Unsigned32"
_CcsUpSpecMgmtToCenterFreq_Object = MibTableColumn
ccsUpSpecMgmtToCenterFreq = _CcsUpSpecMgmtToCenterFreq_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 3, 1, 1, 11),
    _CcsUpSpecMgmtToCenterFreq_Type()
)
ccsUpSpecMgmtToCenterFreq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtToCenterFreq.setStatus("current")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtToCenterFreq.setUnits("KHz")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtToCenterFreq.setDescription("Current center frequency. A value 0 indicates that the interface has no frequency assigned.")


class _CcsUpSpecMgmtFromBandWidth_Type(Unsigned32):
    """Custom type ccsUpSpecMgmtFromBandWidth based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(200, 200),
        ValueRangeConstraint(400, 400),
        ValueRangeConstraint(800, 800),
        ValueRangeConstraint(1600, 1600),
        ValueRangeConstraint(3200, 3200),
        ValueRangeConstraint(6400, 6400),
    )


_CcsUpSpecMgmtFromBandWidth_Type.__name__ = "Unsigned32"
_CcsUpSpecMgmtFromBandWidth_Object = MibTableColumn
ccsUpSpecMgmtFromBandWidth = _CcsUpSpecMgmtFromBandWidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 3, 1, 1, 12),
    _CcsUpSpecMgmtFromBandWidth_Type()
)
ccsUpSpecMgmtFromBandWidth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtFromBandWidth.setStatus("current")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtFromBandWidth.setUnits("KHz")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtFromBandWidth.setDescription("Bandwidth before hopping occurs.")


class _CcsUpSpecMgmtToBandWidth_Type(Unsigned32):
    """Custom type ccsUpSpecMgmtToBandWidth based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(200, 200),
        ValueRangeConstraint(400, 400),
        ValueRangeConstraint(800, 800),
        ValueRangeConstraint(1600, 1600),
        ValueRangeConstraint(3200, 3200),
        ValueRangeConstraint(6400, 6400),
    )


_CcsUpSpecMgmtToBandWidth_Type.__name__ = "Unsigned32"
_CcsUpSpecMgmtToBandWidth_Object = MibTableColumn
ccsUpSpecMgmtToBandWidth = _CcsUpSpecMgmtToBandWidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 3, 1, 1, 13),
    _CcsUpSpecMgmtToBandWidth_Type()
)
ccsUpSpecMgmtToBandWidth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtToBandWidth.setStatus("current")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtToBandWidth.setUnits("KHz")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtToBandWidth.setDescription("Current bandwidth.")


class _CcsUpSpecMgmtFromModProfile_Type(Integer32):
    """Custom type ccsUpSpecMgmtFromModProfile based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CcsUpSpecMgmtFromModProfile_Type.__name__ = "Integer32"
_CcsUpSpecMgmtFromModProfile_Object = MibTableColumn
ccsUpSpecMgmtFromModProfile = _CcsUpSpecMgmtFromModProfile_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 3, 1, 1, 14),
    _CcsUpSpecMgmtFromModProfile_Type()
)
ccsUpSpecMgmtFromModProfile.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtFromModProfile.setStatus("current")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtFromModProfile.setDescription("Modulation profile index before hopping occurs. It is the index identical to the docsIfModIndex in the docsIfCmtsModulationTable. For the detailed descriptions, see the docsIfCmtsModulationTable and docsIfCmtsModIndex DESCRIPTIONS.")


class _CcsUpSpecMgmtToModProfile_Type(Integer32):
    """Custom type ccsUpSpecMgmtToModProfile based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CcsUpSpecMgmtToModProfile_Type.__name__ = "Integer32"
_CcsUpSpecMgmtToModProfile_Object = MibTableColumn
ccsUpSpecMgmtToModProfile = _CcsUpSpecMgmtToModProfile_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 3, 1, 1, 15),
    _CcsUpSpecMgmtToModProfile_Type()
)
ccsUpSpecMgmtToModProfile.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtToModProfile.setStatus("current")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtToModProfile.setDescription("The current modulation profile index. It is the index identical to the docsIfModIndex in the docsIfCmtsModulationTable. For the detailed descriptions, see the docsIfCmtsModulationTable and docsIfCmtsModIndex DESCRIPTIONS.")


class _CcsUpSpecMgmtSNR_Type(Integer32):
    """Custom type ccsUpSpecMgmtSNR based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-100, 100),
    )


_CcsUpSpecMgmtSNR_Type.__name__ = "Integer32"
_CcsUpSpecMgmtSNR_Object = MibTableColumn
ccsUpSpecMgmtSNR = _CcsUpSpecMgmtSNR_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 3, 1, 1, 16),
    _CcsUpSpecMgmtSNR_Type()
)
ccsUpSpecMgmtSNR.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtSNR.setStatus("current")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtSNR.setUnits("dB")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtSNR.setDescription("Current SNR. A value -99 indicates the system detected no modem on line, and a value of -100 indicates the system was unable to retrieve the SNR value.")
_CcsUpSpecMgmtUpperBoundFreq_Type = CCSFrequency
_CcsUpSpecMgmtUpperBoundFreq_Object = MibTableColumn
ccsUpSpecMgmtUpperBoundFreq = _CcsUpSpecMgmtUpperBoundFreq_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 3, 1, 1, 17),
    _CcsUpSpecMgmtUpperBoundFreq_Type()
)
ccsUpSpecMgmtUpperBoundFreq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtUpperBoundFreq.setStatus("current")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtUpperBoundFreq.setUnits("KHz")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtUpperBoundFreq.setDescription("Upper bound frequency that the upstream supports.")


class _CcsUpSpecMgmtCnrThres1_Type(Integer32):
    """Custom type ccsUpSpecMgmtCnrThres1 based on Integer32"""
    defaultValue = 25

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(5, 35),
    )


_CcsUpSpecMgmtCnrThres1_Type.__name__ = "Integer32"
_CcsUpSpecMgmtCnrThres1_Object = MibTableColumn
ccsUpSpecMgmtCnrThres1 = _CcsUpSpecMgmtCnrThres1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 3, 1, 1, 18),
    _CcsUpSpecMgmtCnrThres1_Type()
)
ccsUpSpecMgmtCnrThres1.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtCnrThres1.setStatus("current")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtCnrThres1.setUnits("dB")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtCnrThres1.setDescription("The Carrier to Noise (CNR) threshold. This object is applicable for modulation profile 1. When the CMTS detects that the CNR goes lower than ccsUpSpecMgmtCnrThres1, it switches to profile 2. Therefore, ccsUpSpecMgmtCnrThres1 should be larger than ccsUpSpecMgmtCnrThres2. A value 0 indicates to bypass the threshold check.")


class _CcsUpSpecMgmtCnrThres2_Type(Integer32):
    """Custom type ccsUpSpecMgmtCnrThres2 based on Integer32"""
    defaultValue = 15

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(5, 35),
    )


_CcsUpSpecMgmtCnrThres2_Type.__name__ = "Integer32"
_CcsUpSpecMgmtCnrThres2_Object = MibTableColumn
ccsUpSpecMgmtCnrThres2 = _CcsUpSpecMgmtCnrThres2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 3, 1, 1, 19),
    _CcsUpSpecMgmtCnrThres2_Type()
)
ccsUpSpecMgmtCnrThres2.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtCnrThres2.setStatus("current")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtCnrThres2.setUnits("dB")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtCnrThres2.setDescription("The Carrier to Noise (CNR) threshold. This object is applicable for modulation profile 2. Refer to ccsUpSpecMgmtCriteria on how ccsUpSpecMgmtCnrThres2 can trigger a change in frequency, modulation or channel width. A value 0 indicates to bypass the threshold check. Note: The SNMP SET is rejected if both ccsUpSpecMgmtCnrThres1, ccsUpSpecMgmtCnrThres2 are non-zero and ccsUpSpecMgmtCnrThres2 is higher than ccsUpSpecMgmtCnrThres1.")


class _CcsUpSpecMgmtCNR_Type(Integer32):
    """Custom type ccsUpSpecMgmtCNR based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-100, 100),
    )


_CcsUpSpecMgmtCNR_Type.__name__ = "Integer32"
_CcsUpSpecMgmtCNR_Object = MibTableColumn
ccsUpSpecMgmtCNR = _CcsUpSpecMgmtCNR_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 3, 1, 1, 20),
    _CcsUpSpecMgmtCNR_Type()
)
ccsUpSpecMgmtCNR.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtCNR.setStatus("current")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtCNR.setUnits("dB")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtCNR.setDescription("Current CNR. A value -99 indicates the system detected no modem on line, and a value of -100 indicates the system was unable to retrieve the CNR value.")


class _CcsUpSpecMgmtMissedMaintMsgThres_Type(Integer32):
    """Custom type ccsUpSpecMgmtMissedMaintMsgThres based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CcsUpSpecMgmtMissedMaintMsgThres_Type.__name__ = "Integer32"
_CcsUpSpecMgmtMissedMaintMsgThres_Object = MibTableColumn
ccsUpSpecMgmtMissedMaintMsgThres = _CcsUpSpecMgmtMissedMaintMsgThres_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 3, 1, 1, 21),
    _CcsUpSpecMgmtMissedMaintMsgThres_Type()
)
ccsUpSpecMgmtMissedMaintMsgThres.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtMissedMaintMsgThres.setStatus("current")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtMissedMaintMsgThres.setDescription("The missed maintenance message threshold in percentage. A value 0 indicates that the interface has no spectrum group assigned. i.e. ccsUpSpecMgmtSpecGroup equals 0.")


class _CcsUpSpecMgmtHopPeriod_Type(Integer32):
    """Custom type ccsUpSpecMgmtHopPeriod based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1, 3600),
    )


_CcsUpSpecMgmtHopPeriod_Type.__name__ = "Integer32"
_CcsUpSpecMgmtHopPeriod_Object = MibTableColumn
ccsUpSpecMgmtHopPeriod = _CcsUpSpecMgmtHopPeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 3, 1, 1, 22),
    _CcsUpSpecMgmtHopPeriod_Type()
)
ccsUpSpecMgmtHopPeriod.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtHopPeriod.setStatus("current")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtHopPeriod.setUnits("seconds")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtHopPeriod.setDescription("The minimum time between frequency hops in seconds. A value 0 indicates that the interface has no spectrum group assigned. i.e. ccsUpSpecMgmtSpecGroup equals to 0.")


class _CcsUpSpecMgmtCriteria_Type(Bits):
    """Custom type ccsUpSpecMgmtCriteria based on Bits"""
    namedValues = NamedValues(
        *(("snrBelowThres", 0),
          ("cnrBelowThres", 1),
          ("corrFecAboveThres", 2),
          ("uncorrFecAboveThres", 3),
          ("snrAboveThres", 4),
          ("cnrAboveThres", 5),
          ("corrFecBelowThres", 6),
          ("uncorrFecBelowThres", 7),
          ("noActiveModem", 8),
          ("uncorrFecAboveSecondThres", 9),
          ("others", 10))
    )

_CcsUpSpecMgmtCriteria_Type.__name__ = "Bits"
_CcsUpSpecMgmtCriteria_Object = MibTableColumn
ccsUpSpecMgmtCriteria = _CcsUpSpecMgmtCriteria_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 3, 1, 1, 23),
    _CcsUpSpecMgmtCriteria_Type()
)
ccsUpSpecMgmtCriteria.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtCriteria.setStatus("current")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtCriteria.setDescription("Defines the criteria that trigger a change in frequency hopping, modulation or channel width. Depending on the type of linecards, the criteria are slightly different: For the linecards that have no Hardware Based Spectrum Management capability like the uBR-MC1xC, change in modulation or frequency occurs in the following criteria: 1) Change from modulation profile 1 to modulation profile 2 would occur when CMTS detects the SNR that goes below the threshold and either corr FEC or uncorr FEC is above the threshold. In this case, snrBelowThres and either corrFecAboveThres or uncorrFecAboveThres bits will get set. 2) Change from modulation profile 2 to modulation profile 1 would occur when CMTS detects the SNR goes above the threshold+3 and both corr FEC and uncorr FEC are below the threshold. In this case, snrAboveThres and corrFecBelowThres and uncorrFecBelowThres bits will get set. 3) Change in frequency or frequency hopping would occur when CMTS detects no active modem on the link. In this case, noActiveModem bit will get set accordingly. For the linecards that have the Hardware Based Spectrum Management capability, change in frequency, modulation or channel width occurs in the following criteria: 1) when CMTS detects the SNR or CNR goes below the threshold and either corr FEC or uncorr FEC is above the threshold. In this case, either snrBelowThres or cnrBelowThres and either corrFecAboveThres or uncorrFecAboveThres bits will get set. 2) when CMTS detects the SNR or CNR goes above the threshold + 3 and both corr FEC and uncorr FEC are below the threshold. In this case, either snrAboveThres or cnrAboveThres and both corrFecBelowThres and uncorrFecBelowThres bits will get set. 3) when CMTS detects no active modem on the link or uncorr FEC is above ccsUpSpecMgmtFecUnCorrectThres2. In this case noActiveModem or uncorrFecAboveSecondThres bit will get set accordingly. Note: The order of frequency, modulation or channel width changes for the advanced spectrum management linecards will be determined based on the selection of the ccsUpSpecMgmtHopPriority.")


class _CcsUpSpecMgmtSpecGroup_Type(Unsigned32):
    """Custom type ccsUpSpecMgmtSpecGroup based on Unsigned32"""
    defaultValue = 0


_CcsUpSpecMgmtSpecGroup_Type.__name__ = "Unsigned32"
_CcsUpSpecMgmtSpecGroup_Object = MibTableColumn
ccsUpSpecMgmtSpecGroup = _CcsUpSpecMgmtSpecGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 3, 1, 1, 24),
    _CcsUpSpecMgmtSpecGroup_Type()
)
ccsUpSpecMgmtSpecGroup.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtSpecGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtSpecGroup.setDescription("The spectrum group assigned to the upstream. The value of 0 for the object indicates that the upstream has no spectrum group assigned.")


class _CcsUpSpecMgmtSharedSpectrum_Type(Unsigned32):
    """Custom type ccsUpSpecMgmtSharedSpectrum based on Unsigned32"""
    defaultValue = 0


_CcsUpSpecMgmtSharedSpectrum_Type.__name__ = "Unsigned32"
_CcsUpSpecMgmtSharedSpectrum_Object = MibTableColumn
ccsUpSpecMgmtSharedSpectrum = _CcsUpSpecMgmtSharedSpectrum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 3, 1, 1, 25),
    _CcsUpSpecMgmtSharedSpectrum_Type()
)
ccsUpSpecMgmtSharedSpectrum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtSharedSpectrum.setStatus("current")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtSharedSpectrum.setDescription("The fiber-node assigned to the upstreams. Upstreams having same fiber-node number indicates that they physically combine together into same RF domain and must have unique frequency assigned. The value of 0 for the object indicates that the upstream is not physically combine with any others.")
_CcsSpecGroupFreqTable_Object = MibTable
ccsSpecGroupFreqTable = _CcsSpecGroupFreqTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 3, 2)
)
if mibBuilder.loadTexts:
    ccsSpecGroupFreqTable.setStatus("current")
if mibBuilder.loadTexts:
    ccsSpecGroupFreqTable.setDescription("This table contains the frequency and band configuration of the spectrum group.")
_CcsSpecGroupFreqEntry_Object = MibTableRow
ccsSpecGroupFreqEntry = _CcsSpecGroupFreqEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 3, 2, 1)
)
ccsSpecGroupFreqEntry.setIndexNames(
    (0, "CISCO-CABLE-SPECTRUM-MIB", "ccsSpecGroupNumber"),
    (0, "CISCO-CABLE-SPECTRUM-MIB", "ccsSpecGroupFreqIndex"),
)
if mibBuilder.loadTexts:
    ccsSpecGroupFreqEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccsSpecGroupFreqEntry.setDescription("An entry in ccsSpecGroupFreqTable. Each entry represents a center frequency or a frequency band configured for the spectrum group.")


class _CcsSpecGroupFreqIndex_Type(Unsigned32):
    """Custom type ccsSpecGroupFreqIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CcsSpecGroupFreqIndex_Type.__name__ = "Unsigned32"
_CcsSpecGroupFreqIndex_Object = MibTableColumn
ccsSpecGroupFreqIndex = _CcsSpecGroupFreqIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 3, 2, 1, 1),
    _CcsSpecGroupFreqIndex_Type()
)
ccsSpecGroupFreqIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccsSpecGroupFreqIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccsSpecGroupFreqIndex.setDescription("An arbitrary index to uniquely identify frequencies or bands configured in spectrum group.")


class _CcsSpecGroupFreqType_Type(Integer32):
    """Custom type ccsSpecGroupFreqType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("centerFreq", 1),
          ("bandFreq", 2))
    )


_CcsSpecGroupFreqType_Type.__name__ = "Integer32"
_CcsSpecGroupFreqType_Object = MibTableColumn
ccsSpecGroupFreqType = _CcsSpecGroupFreqType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 3, 2, 1, 2),
    _CcsSpecGroupFreqType_Type()
)
ccsSpecGroupFreqType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccsSpecGroupFreqType.setStatus("current")
if mibBuilder.loadTexts:
    ccsSpecGroupFreqType.setDescription("The type of the frequency configured in spectrum group. This is a mandatory object and can be modified when the row is active. If the value of centerFreq(1) is specified, the values of the corresponding instance of ccsSpecGroupFreqLower and csSpecGroupFreqUpper object must be identical. If the value of bandFreq(2) is specified, the values of the corresponding instance of ccsSpecGroupFreqLower and csSpecGroupFreqUpper must be unique.")


class _CcsSpecGroupFreqLower_Type(Integer32):
    """Custom type ccsSpecGroupFreqLower based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000000000),
    )


_CcsSpecGroupFreqLower_Type.__name__ = "Integer32"
_CcsSpecGroupFreqLower_Object = MibTableColumn
ccsSpecGroupFreqLower = _CcsSpecGroupFreqLower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 3, 2, 1, 3),
    _CcsSpecGroupFreqLower_Type()
)
ccsSpecGroupFreqLower.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccsSpecGroupFreqLower.setStatus("current")
if mibBuilder.loadTexts:
    ccsSpecGroupFreqLower.setUnits("Hz")
if mibBuilder.loadTexts:
    ccsSpecGroupFreqLower.setDescription("The lower frequency configured in spectrum group. This is a mandatory object and can be modified when the row is active. To configure a band frequency in the spectrum group, the value of this object must be lower than the value of the corresponding instance of ccsSpecGroupFreqUpper. To configure a fixed center frequency in the spectrum group, the value of this object must be equal to the value of the corresponding instance of ccsSpecGroupFreqUpper.")


class _CcsSpecGroupFreqUpper_Type(Integer32):
    """Custom type ccsSpecGroupFreqUpper based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000000000),
    )


_CcsSpecGroupFreqUpper_Type.__name__ = "Integer32"
_CcsSpecGroupFreqUpper_Object = MibTableColumn
ccsSpecGroupFreqUpper = _CcsSpecGroupFreqUpper_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 3, 2, 1, 4),
    _CcsSpecGroupFreqUpper_Type()
)
ccsSpecGroupFreqUpper.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccsSpecGroupFreqUpper.setStatus("current")
if mibBuilder.loadTexts:
    ccsSpecGroupFreqUpper.setUnits("Hz")
if mibBuilder.loadTexts:
    ccsSpecGroupFreqUpper.setDescription("The upper frequency configured in spectrum group. This is a mandatory object and can be modified when the row is active. To configure a band frequency in the spectrum group, the value of this object must be greater than the value of the corresponding instance of ccsSpecGroupFreqLower. To configure a fixed center frequency in the spectrum group, the value of this object must be equal to the value of the corresponding instance of ccsSpecGroupFreqLower.")
_CcsSpecGroupStorage_Type = StorageType
_CcsSpecGroupStorage_Object = MibTableColumn
ccsSpecGroupStorage = _CcsSpecGroupStorage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 3, 2, 1, 5),
    _CcsSpecGroupStorage_Type()
)
ccsSpecGroupStorage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccsSpecGroupStorage.setStatus("current")
if mibBuilder.loadTexts:
    ccsSpecGroupStorage.setDescription("The storage type for this conceptual row.")
_CcsSpecGroupRowStatus_Type = RowStatus
_CcsSpecGroupRowStatus_Object = MibTableColumn
ccsSpecGroupRowStatus = _CcsSpecGroupRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 1, 3, 2, 1, 6),
    _CcsSpecGroupRowStatus_Type()
)
ccsSpecGroupRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccsSpecGroupRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccsSpecGroupRowStatus.setDescription("The status of this conceptual row. This object is used for creating/deleting entries in ccsSpecGroupFreqTable. A conceptual row may not be created via SNMP without explicitly setting the value of ccsSpecGroupRowStatus to createAndGo(4). A conceptual row can not have the status of active(1) until proper values have been assigned to the mandatory objects ccsSpecGroupFreqType, ccsSpecGroupFreqLower, and ccsSpecGroupFreqUpper. A conceptual row may be modified or deleted any time. If the frequency represents by the row has been assigned to a cable upstream interface, modifying or deleting such row would cause the cable upstream interface frequency reassignment.")
_CiscoCableSpectrumMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
ciscoCableSpectrumMIBNotificationPrefix = _CiscoCableSpectrumMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 2)
)
_CcsMIBNotifications_ObjectIdentity = ObjectIdentity
ccsMIBNotifications = _CcsMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 2, 0)
)
_CiscoCableSpectrumMIBConformance_ObjectIdentity = ObjectIdentity
ciscoCableSpectrumMIBConformance = _CiscoCableSpectrumMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 3)
)
_CiscoCableSpectrumMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoCableSpectrumMIBCompliances = _CiscoCableSpectrumMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 3, 1)
)
_CiscoCableSpectrumMIBGroups_ObjectIdentity = ObjectIdentity
ciscoCableSpectrumMIBGroups = _CiscoCableSpectrumMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 3, 2)
)

# Managed Objects groups

ccsFlapGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 3, 2, 1)
)
ccsFlapGroup.setObjects(
      *(("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapListMaxSize"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapListCurrentSize"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapAging"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapInsertionTime"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapUpstreamIfIndex"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapDownstreamIfIndex"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapInsertionFails"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapHits"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapMisses"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapCrcErrors"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapPowerAdjustments"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapTotal"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapLastFlapTime"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapCreateTime"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapRowStatus"))
)
if mibBuilder.loadTexts:
    ccsFlapGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccsFlapGroup.setDescription("Group of objects implemented in CMTS providing Flap List information. This object group has been deprecated and replaced by ccsFlapGroupRev1.")

ccsSpectrumGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 3, 2, 2)
)
ccsSpectrumGroup.setObjects(
      *(("CISCO-CABLE-SPECTRUM-MIB", "ccsSpectrumRequestIfIndex"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsSpectrumRequestMacAddr"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsSpectrumRequestUpperFreq"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsSpectrumRequestLowFreq"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsSpectrumRequestResolution"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsSpectrumRequestStartTime"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsSpectrumRequestStoppedTime"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsSpectrumRequestOperation"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsSpectrumRequestOperState"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsSpectrumRequestStatus"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsSpectrumDataFreq"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsSpectrumDataPower"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsSNRRequestMacAddr"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsSNRRequestSNR"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsSNRRequestStartTime"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsSNRRequestStoppedTime"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsSNRRequestOperation"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsSNRRequestOperState"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsSNRRequestStatus"))
)
if mibBuilder.loadTexts:
    ccsSpectrumGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccsSpectrumGroup.setDescription("Group of objects implemented in Cable Modem Termination Systems providing upstream spectrum data information.")

ccsUpSpecMgmtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 3, 2, 3)
)
ccsUpSpecMgmtGroup.setObjects(
      *(("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtHopPriority"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtSnrThres1"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtSnrThres2"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtFecCorrectThres1"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtFecCorrectThres2"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtFecUnCorrectThres1"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtFecUnCorrectThres2"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtSnrPollPeriod"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtHopCondition"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtFromCenterFreq"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtToCenterFreq"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtFromBandWidth"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtToBandWidth"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtFromModProfile"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtToModProfile"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtSNR"))
)
if mibBuilder.loadTexts:
    ccsUpSpecMgmtGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtGroup.setDescription("Group of objects implemented in Cable Modem Termination Systems for configuring cable upstream interface attributes which are used to increase the performance and proactive hopping.")

ccsFlapGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 3, 2, 5)
)
ccsFlapGroupRev1.setObjects(
      *(("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapListMaxSize"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapListCurrentSize"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapAging"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapInsertionTime"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapUpstreamIfIndex"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapDownstreamIfIndex"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapLastFlapTime"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapCreateTime"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapRowStatus"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapInsertionFailNum"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapHitNum"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapMissNum"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapCrcErrorNum"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapPowerAdjustmentNum"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapTotalNum"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapResetNow"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapLastResetTime"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapPowerAdjustThreshold"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapMissThreshold"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapResetAll"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapClearAll"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapLastClearTime"))
)
if mibBuilder.loadTexts:
    ccsFlapGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccsFlapGroupRev1.setDescription("Group of objects implemented in CMTS providing Flap List information. This object group has been deprecated and replaced by ccsFlapGroupRev2.")

ccsUpSpecMgmtGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 3, 2, 6)
)
ccsUpSpecMgmtGroupRev1.setObjects(
      *(("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtHopPriority"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtSnrThres1"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtSnrThres2"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtFecCorrectThres1"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtFecCorrectThres2"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtFecUnCorrectThres1"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtFecUnCorrectThres2"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtHopCondition"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtFromCenterFreq"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtToCenterFreq"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtFromBandWidth"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtToBandWidth"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtFromModProfile"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtToModProfile"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtSNR"))
)
if mibBuilder.loadTexts:
    ccsUpSpecMgmtGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtGroupRev1.setDescription("Group of objects implemented in Cable Modem Termination Systems for configuring cable upstream interface attributes which are used to increase the performance and proactive hopping. This object group has been deprecated and replaced by ccsUpSpecMgmtGroupRev2.")

ccsFlapGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 3, 2, 7)
)
ccsFlapGroupRev2.setObjects(
      *(("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapListMaxSize"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapListCurrentSize"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapAging"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapInsertionTime"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsCmFlapLastFlapTime"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsCmFlapCreateTime"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsCmFlapInsertionFailNum"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsCmFlapHitNum"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsCmFlapMissNum"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsCmFlapCrcErrorNum"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsCmFlapPowerAdjustmentNum"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsCmFlapTotalNum"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsCmFlapResetNow"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsCmFlapLastResetTime"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsCmFlapRowStatus"))
)
if mibBuilder.loadTexts:
    ccsFlapGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    ccsFlapGroupRev2.setDescription("Group of objects implemented in CMTS providing Flap List information.")

ccsUpSpecMgmtGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 3, 2, 8)
)
ccsUpSpecMgmtGroupRev2.setObjects(
      *(("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtHopPriority"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtSnrThres1"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtSnrThres2"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtFecCorrectThres1"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtFecCorrectThres2"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtFecUnCorrectThres1"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtFecUnCorrectThres2"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtHopCondition"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtFromCenterFreq"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtToCenterFreq"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtFromBandWidth"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtToBandWidth"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtFromModProfile"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtToModProfile"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtSNR"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtUpperBoundFreq"))
)
if mibBuilder.loadTexts:
    ccsUpSpecMgmtGroupRev2.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtGroupRev2.setDescription("Group of objects implemented in Cable Modem Termination Systems for configuring cable upstream interface attributes.")

ccsUpSpecMgmtGroupRev3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 3, 2, 10)
)
ccsUpSpecMgmtGroupRev3.setObjects(
      *(("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtHopPriority"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtSnrThres1"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtSnrThres2"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtFecCorrectThres1"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtFecUnCorrectThres1"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtFecUnCorrectThres2"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtFromCenterFreq"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtToCenterFreq"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtFromBandWidth"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtToBandWidth"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtFromModProfile"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtToModProfile"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtSNR"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtUpperBoundFreq"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtCnrThres1"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtCnrThres2"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtCNR"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtMissedMaintMsgThres"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtHopPeriod"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtCriteria"))
)
if mibBuilder.loadTexts:
    ccsUpSpecMgmtGroupRev3.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtGroupRev3.setDescription("Group of objects implemented in Cable Modem Termination Systems for configuring cable upstream interface attributes.")

ccsSpecGroupFreqGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 3, 2, 11)
)
ccsSpecGroupFreqGroup.setObjects(
      *(("CISCO-CABLE-SPECTRUM-MIB", "ccsSpecGroupFreqType"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsSpecGroupFreqLower"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsSpecGroupFreqUpper"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsSpecGroupStorage"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsSpecGroupRowStatus"))
)
if mibBuilder.loadTexts:
    ccsSpecGroupFreqGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccsSpecGroupFreqGroup.setDescription("Global spectrum group frequency / band definition.")

ccsUpSpecMgmtGroupRev4 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 3, 2, 12)
)
ccsUpSpecMgmtGroupRev4.setObjects(
      *(("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtHopPriority"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtSnrThres1"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtSnrThres2"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtFecCorrectThres1"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtFecUnCorrectThres1"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtFecUnCorrectThres2"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtFromCenterFreq"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtToCenterFreq"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtFromBandWidth"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtToBandWidth"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtFromModProfile"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtToModProfile"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtSNR"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtUpperBoundFreq"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtCnrThres1"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtCnrThres2"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtCNR"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtMissedMaintMsgThres"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtHopPeriod"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtCriteria"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtSpecGroup"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtSharedSpectrum"))
)
if mibBuilder.loadTexts:
    ccsUpSpecMgmtGroupRev4.setStatus("current")
if mibBuilder.loadTexts:
    ccsUpSpecMgmtGroupRev4.setDescription("Group of objects implemented in Cable Modem Termination Systems for configuring cable upstream interface attributes.")

ccsUpInSpecGroupGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 3, 2, 13)
)
ccsUpInSpecGroupGroup.setObjects(
      *(("CISCO-CABLE-SPECTRUM-MIB", "ccsSpecGroupUpstreamStorage"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsSpecGroupUpstreamRowStatus"))
)
if mibBuilder.loadTexts:
    ccsUpInSpecGroupGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccsUpInSpecGroupGroup.setDescription("Group of objects to populate all cable upstream interfaces in spectrum group.")

ccsUpInFiberNodeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 3, 2, 14)
)
ccsUpInFiberNodeGroup.setObjects(
      *(("CISCO-CABLE-SPECTRUM-MIB", "ccsFiberNodeUpstreamStorage"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsFiberNodeUpstreamRowStatus"))
)
if mibBuilder.loadTexts:
    ccsUpInFiberNodeGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccsUpInFiberNodeGroup.setDescription("Group of objects to populate all cable upstream interfaces in fiber-node.")


# Notification objects

ccsHoppingNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 2, 0, 1)
)
ccsHoppingNotification.setObjects(
      *(("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtHopCondition"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtFromCenterFreq"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtToCenterFreq"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtFromBandWidth"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtToBandWidth"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtFromModProfile"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtToModProfile"))
)
if mibBuilder.loadTexts:
    ccsHoppingNotification.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ccsHoppingNotification.setDescription("A notification is sent when there's a change in frequency (hopping), modulation, or profile. In the case of frequency hopping, ccsUpSpecMgmtHopCondition would indicate whether SNR or modemOffline that caused the hopping.")

ccsSpecMgmtNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 2, 0, 2)
)
ccsSpecMgmtNotification.setObjects(
      *(("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtCriteria"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtFromCenterFreq"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtToCenterFreq"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtFromBandWidth"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtToBandWidth"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtFromModProfile"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtToModProfile"))
)
if mibBuilder.loadTexts:
    ccsSpecMgmtNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccsSpecMgmtNotification.setDescription("A notification is sent when there's a change in frequency hopping, modulation, or profile. ccsUpSpecMgmtCriteria is used to indicate the cause(s).")


# Notifications groups

ccsNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 3, 2, 4)
)
ccsNotificationGroup.setObjects(
    ("CISCO-CABLE-SPECTRUM-MIB", "ccsHoppingNotification")
)
if mibBuilder.loadTexts:
    ccsNotificationGroup.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ccsNotificationGroup.setDescription("The notification which a CISCO-CABLE-SPECTRUM-MIB entity is required to implement.")

ccsNotificationGroupRev1 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 3, 2, 9)
)
ccsNotificationGroupRev1.setObjects(
    ("CISCO-CABLE-SPECTRUM-MIB", "ccsSpecMgmtNotification")
)
if mibBuilder.loadTexts:
    ccsNotificationGroupRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccsNotificationGroupRev1.setDescription("The notification which a CISCO-CABLE-SPECTRUM-MIB entity is required to implement.")


# Agent capabilities


# Module compliance

ccsCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 3, 1, 1)
)
ccsCompliance.setObjects(
    ("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapGroup")
)
if mibBuilder.loadTexts:
    ccsCompliance.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ccsCompliance.setDescription("The compliance statement for devices that implement DOCSIS-compliant Radio Frequency Interfaces and Spectrum Management features.")

ccsCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 3, 1, 2)
)
ccsCompliance2.setObjects(
      *(("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapGroup"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsSpectrumGroup"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtGroup"))
)
if mibBuilder.loadTexts:
    ccsCompliance2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ccsCompliance2.setDescription("The compliance statement for devices that implement DOCSIS- compliant Radio Frequency Interfaces and Spectrum Management features. This compliance is deprecated and replaced by ccsCompliance3.")

ccsCompliance3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 3, 1, 3)
)
ccsCompliance3.setObjects(
      *(("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapGroupRev1"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsSpectrumGroup"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtGroup"))
)
if mibBuilder.loadTexts:
    ccsCompliance3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ccsCompliance3.setDescription("The compliance statement for devices that implement DOCSIS- compliant Radio Frequency Interfaces and Spectrum Management features.")

ccsCompliance4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 3, 1, 4)
)
ccsCompliance4.setObjects(
      *(("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapGroupRev1"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsSpectrumGroup"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsNotificationGroup"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtGroupRev1"))
)
if mibBuilder.loadTexts:
    ccsCompliance4.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ccsCompliance4.setDescription("The compliance statement for devices that implement DOCSIS- compliant Radio Frequency Interfaces and Spectrum Management features.")

ccsCompliance5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 3, 1, 5)
)
ccsCompliance5.setObjects(
      *(("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapGroupRev2"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsSpectrumGroup"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsNotificationGroup"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtGroupRev2"))
)
if mibBuilder.loadTexts:
    ccsCompliance5.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ccsCompliance5.setDescription("The compliance statement for devices that implement DOCSIS- compliant Radio Frequency Interfaces and Spectrum Management features.")

ccsCompliance6 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 3, 1, 6)
)
ccsCompliance6.setObjects(
      *(("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapGroupRev2"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsSpectrumGroup"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsNotificationGroupRev1"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtGroupRev3"))
)
if mibBuilder.loadTexts:
    ccsCompliance6.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ccsCompliance6.setDescription("The compliance statement for devices that implement DOCSIS- compliant Radio Frequency Interfaces and Spectrum Management features.")

ccsCompliance7 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 114, 3, 1, 7)
)
ccsCompliance7.setObjects(
      *(("CISCO-CABLE-SPECTRUM-MIB", "ccsFlapGroupRev2"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsSpectrumGroup"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsNotificationGroupRev1"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpSpecMgmtGroupRev4"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsSpecGroupFreqGroup"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpInSpecGroupGroup"),
        ("CISCO-CABLE-SPECTRUM-MIB", "ccsUpInFiberNodeGroup"))
)
if mibBuilder.loadTexts:
    ccsCompliance7.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccsCompliance7.setDescription("The compliance statement for devices that implement DOCSIS- compliant Radio Frequency Interfaces and Spectrum Management features.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CABLE-SPECTRUM-MIB",
    **{"CCSFrequency": CCSFrequency,
       "CCSMeasuredFrequency": CCSMeasuredFrequency,
       "CCSRequestOperation": CCSRequestOperation,
       "CCSRequestOperState": CCSRequestOperState,
       "ciscoCableSpectrumMIB": ciscoCableSpectrumMIB,
       "ciscoCableSpectrumMIBObjects": ciscoCableSpectrumMIBObjects,
       "ccsFlapObjects": ccsFlapObjects,
       "ccsFlapListMaxSize": ccsFlapListMaxSize,
       "ccsFlapListCurrentSize": ccsFlapListCurrentSize,
       "ccsFlapAging": ccsFlapAging,
       "ccsFlapInsertionTime": ccsFlapInsertionTime,
       "ccsFlapTable": ccsFlapTable,
       "ccsFlapEntry": ccsFlapEntry,
       "ccsFlapMacAddr": ccsFlapMacAddr,
       "ccsFlapUpstreamIfIndex": ccsFlapUpstreamIfIndex,
       "ccsFlapDownstreamIfIndex": ccsFlapDownstreamIfIndex,
       "ccsFlapInsertionFails": ccsFlapInsertionFails,
       "ccsFlapHits": ccsFlapHits,
       "ccsFlapMisses": ccsFlapMisses,
       "ccsFlapCrcErrors": ccsFlapCrcErrors,
       "ccsFlapPowerAdjustments": ccsFlapPowerAdjustments,
       "ccsFlapTotal": ccsFlapTotal,
       "ccsFlapLastFlapTime": ccsFlapLastFlapTime,
       "ccsFlapCreateTime": ccsFlapCreateTime,
       "ccsFlapRowStatus": ccsFlapRowStatus,
       "ccsFlapInsertionFailNum": ccsFlapInsertionFailNum,
       "ccsFlapHitNum": ccsFlapHitNum,
       "ccsFlapMissNum": ccsFlapMissNum,
       "ccsFlapCrcErrorNum": ccsFlapCrcErrorNum,
       "ccsFlapPowerAdjustmentNum": ccsFlapPowerAdjustmentNum,
       "ccsFlapTotalNum": ccsFlapTotalNum,
       "ccsFlapResetNow": ccsFlapResetNow,
       "ccsFlapLastResetTime": ccsFlapLastResetTime,
       "ccsFlapPowerAdjustThreshold": ccsFlapPowerAdjustThreshold,
       "ccsFlapMissThreshold": ccsFlapMissThreshold,
       "ccsFlapResetAll": ccsFlapResetAll,
       "ccsFlapClearAll": ccsFlapClearAll,
       "ccsFlapLastClearTime": ccsFlapLastClearTime,
       "ccsCmFlapTable": ccsCmFlapTable,
       "ccsCmFlapEntry": ccsCmFlapEntry,
       "ccsCmFlapDownstreamIfIndex": ccsCmFlapDownstreamIfIndex,
       "ccsCmFlapUpstreamIfIndex": ccsCmFlapUpstreamIfIndex,
       "ccsCmFlapMacAddr": ccsCmFlapMacAddr,
       "ccsCmFlapLastFlapTime": ccsCmFlapLastFlapTime,
       "ccsCmFlapCreateTime": ccsCmFlapCreateTime,
       "ccsCmFlapInsertionFailNum": ccsCmFlapInsertionFailNum,
       "ccsCmFlapHitNum": ccsCmFlapHitNum,
       "ccsCmFlapMissNum": ccsCmFlapMissNum,
       "ccsCmFlapCrcErrorNum": ccsCmFlapCrcErrorNum,
       "ccsCmFlapPowerAdjustmentNum": ccsCmFlapPowerAdjustmentNum,
       "ccsCmFlapTotalNum": ccsCmFlapTotalNum,
       "ccsCmFlapResetNow": ccsCmFlapResetNow,
       "ccsCmFlapLastResetTime": ccsCmFlapLastResetTime,
       "ccsCmFlapRowStatus": ccsCmFlapRowStatus,
       "ccsSpectrumObjects": ccsSpectrumObjects,
       "ccsSpectrumRequestTable": ccsSpectrumRequestTable,
       "ccsSpectrumRequestEntry": ccsSpectrumRequestEntry,
       "ccsSpectrumRequestIndex": ccsSpectrumRequestIndex,
       "ccsSpectrumRequestIfIndex": ccsSpectrumRequestIfIndex,
       "ccsSpectrumRequestMacAddr": ccsSpectrumRequestMacAddr,
       "ccsSpectrumRequestLowFreq": ccsSpectrumRequestLowFreq,
       "ccsSpectrumRequestUpperFreq": ccsSpectrumRequestUpperFreq,
       "ccsSpectrumRequestResolution": ccsSpectrumRequestResolution,
       "ccsSpectrumRequestOperation": ccsSpectrumRequestOperation,
       "ccsSpectrumRequestOperState": ccsSpectrumRequestOperState,
       "ccsSpectrumRequestStartTime": ccsSpectrumRequestStartTime,
       "ccsSpectrumRequestStoppedTime": ccsSpectrumRequestStoppedTime,
       "ccsSpectrumRequestStatus": ccsSpectrumRequestStatus,
       "ccsSpectrumDataTable": ccsSpectrumDataTable,
       "ccsSpectrumDataEntry": ccsSpectrumDataEntry,
       "ccsSpectrumDataFreq": ccsSpectrumDataFreq,
       "ccsSpectrumDataPower": ccsSpectrumDataPower,
       "ccsSNRRequestTable": ccsSNRRequestTable,
       "ccsSNRRequestEntry": ccsSNRRequestEntry,
       "ccsSNRRequestIndex": ccsSNRRequestIndex,
       "ccsSNRRequestMacAddr": ccsSNRRequestMacAddr,
       "ccsSNRRequestSNR": ccsSNRRequestSNR,
       "ccsSNRRequestOperation": ccsSNRRequestOperation,
       "ccsSNRRequestOperState": ccsSNRRequestOperState,
       "ccsSNRRequestStartTime": ccsSNRRequestStartTime,
       "ccsSNRRequestStoppedTime": ccsSNRRequestStoppedTime,
       "ccsSNRRequestStatus": ccsSNRRequestStatus,
       "ccsUpInSpecGroupTable": ccsUpInSpecGroupTable,
       "ccsUpInSpecGroupEntry": ccsUpInSpecGroupEntry,
       "ccsSpecGroupNumber": ccsSpecGroupNumber,
       "ccsSpecGroupUpstreamIfIndex": ccsSpecGroupUpstreamIfIndex,
       "ccsSpecGroupUpstreamStorage": ccsSpecGroupUpstreamStorage,
       "ccsSpecGroupUpstreamRowStatus": ccsSpecGroupUpstreamRowStatus,
       "ccsUpInFiberNodeTable": ccsUpInFiberNodeTable,
       "ccsUpInFiberNodeEntry": ccsUpInFiberNodeEntry,
       "ccsFiberNodeNumber": ccsFiberNodeNumber,
       "ccsFiberNodeUpstreamIfIndex": ccsFiberNodeUpstreamIfIndex,
       "ccsFiberNodeUpstreamStorage": ccsFiberNodeUpstreamStorage,
       "ccsFiberNodeUpstreamRowStatus": ccsFiberNodeUpstreamRowStatus,
       "ccsConfigObjects": ccsConfigObjects,
       "ccsUpSpecMgmtTable": ccsUpSpecMgmtTable,
       "ccsUpSpecMgmtEntry": ccsUpSpecMgmtEntry,
       "ccsUpSpecMgmtHopPriority": ccsUpSpecMgmtHopPriority,
       "ccsUpSpecMgmtSnrThres1": ccsUpSpecMgmtSnrThres1,
       "ccsUpSpecMgmtSnrThres2": ccsUpSpecMgmtSnrThres2,
       "ccsUpSpecMgmtFecCorrectThres1": ccsUpSpecMgmtFecCorrectThres1,
       "ccsUpSpecMgmtFecCorrectThres2": ccsUpSpecMgmtFecCorrectThres2,
       "ccsUpSpecMgmtFecUnCorrectThres1": ccsUpSpecMgmtFecUnCorrectThres1,
       "ccsUpSpecMgmtFecUnCorrectThres2": ccsUpSpecMgmtFecUnCorrectThres2,
       "ccsUpSpecMgmtSnrPollPeriod": ccsUpSpecMgmtSnrPollPeriod,
       "ccsUpSpecMgmtHopCondition": ccsUpSpecMgmtHopCondition,
       "ccsUpSpecMgmtFromCenterFreq": ccsUpSpecMgmtFromCenterFreq,
       "ccsUpSpecMgmtToCenterFreq": ccsUpSpecMgmtToCenterFreq,
       "ccsUpSpecMgmtFromBandWidth": ccsUpSpecMgmtFromBandWidth,
       "ccsUpSpecMgmtToBandWidth": ccsUpSpecMgmtToBandWidth,
       "ccsUpSpecMgmtFromModProfile": ccsUpSpecMgmtFromModProfile,
       "ccsUpSpecMgmtToModProfile": ccsUpSpecMgmtToModProfile,
       "ccsUpSpecMgmtSNR": ccsUpSpecMgmtSNR,
       "ccsUpSpecMgmtUpperBoundFreq": ccsUpSpecMgmtUpperBoundFreq,
       "ccsUpSpecMgmtCnrThres1": ccsUpSpecMgmtCnrThres1,
       "ccsUpSpecMgmtCnrThres2": ccsUpSpecMgmtCnrThres2,
       "ccsUpSpecMgmtCNR": ccsUpSpecMgmtCNR,
       "ccsUpSpecMgmtMissedMaintMsgThres": ccsUpSpecMgmtMissedMaintMsgThres,
       "ccsUpSpecMgmtHopPeriod": ccsUpSpecMgmtHopPeriod,
       "ccsUpSpecMgmtCriteria": ccsUpSpecMgmtCriteria,
       "ccsUpSpecMgmtSpecGroup": ccsUpSpecMgmtSpecGroup,
       "ccsUpSpecMgmtSharedSpectrum": ccsUpSpecMgmtSharedSpectrum,
       "ccsSpecGroupFreqTable": ccsSpecGroupFreqTable,
       "ccsSpecGroupFreqEntry": ccsSpecGroupFreqEntry,
       "ccsSpecGroupFreqIndex": ccsSpecGroupFreqIndex,
       "ccsSpecGroupFreqType": ccsSpecGroupFreqType,
       "ccsSpecGroupFreqLower": ccsSpecGroupFreqLower,
       "ccsSpecGroupFreqUpper": ccsSpecGroupFreqUpper,
       "ccsSpecGroupStorage": ccsSpecGroupStorage,
       "ccsSpecGroupRowStatus": ccsSpecGroupRowStatus,
       "ciscoCableSpectrumMIBNotificationPrefix": ciscoCableSpectrumMIBNotificationPrefix,
       "ccsMIBNotifications": ccsMIBNotifications,
       "ccsHoppingNotification": ccsHoppingNotification,
       "ccsSpecMgmtNotification": ccsSpecMgmtNotification,
       "ciscoCableSpectrumMIBConformance": ciscoCableSpectrumMIBConformance,
       "ciscoCableSpectrumMIBCompliances": ciscoCableSpectrumMIBCompliances,
       "ccsCompliance": ccsCompliance,
       "ccsCompliance2": ccsCompliance2,
       "ccsCompliance3": ccsCompliance3,
       "ccsCompliance4": ccsCompliance4,
       "ccsCompliance5": ccsCompliance5,
       "ccsCompliance6": ccsCompliance6,
       "ccsCompliance7": ccsCompliance7,
       "ciscoCableSpectrumMIBGroups": ciscoCableSpectrumMIBGroups,
       "ccsFlapGroup": ccsFlapGroup,
       "ccsSpectrumGroup": ccsSpectrumGroup,
       "ccsUpSpecMgmtGroup": ccsUpSpecMgmtGroup,
       "ccsNotificationGroup": ccsNotificationGroup,
       "ccsFlapGroupRev1": ccsFlapGroupRev1,
       "ccsUpSpecMgmtGroupRev1": ccsUpSpecMgmtGroupRev1,
       "ccsFlapGroupRev2": ccsFlapGroupRev2,
       "ccsUpSpecMgmtGroupRev2": ccsUpSpecMgmtGroupRev2,
       "ccsNotificationGroupRev1": ccsNotificationGroupRev1,
       "ccsUpSpecMgmtGroupRev3": ccsUpSpecMgmtGroupRev3,
       "ccsSpecGroupFreqGroup": ccsSpecGroupFreqGroup,
       "ccsUpSpecMgmtGroupRev4": ccsUpSpecMgmtGroupRev4,
       "ccsUpInSpecGroupGroup": ccsUpInSpecGroupGroup,
       "ccsUpInFiberNodeGroup": ccsUpInFiberNodeGroup}
)
