# SNMP MIB module (SCTE-HMS-QAM-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\SCTE-HMS-QAM-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:38:32 2026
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

(entPhysicalIndex,) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalIndex")

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

(QAMChannelInterleaveMode,
 QAMChannelModulationFormat) = mibBuilder.importSymbols(
    "SCTE-HMS-HEADENDIDENT-TC-MIB",
    "QAMChannelInterleaveMode",
    "QAMChannelModulationFormat")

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
 enterprises,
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
    "enterprises",
    "iso")

(DisplayString,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

heDigitalQamMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 3, 1)
)
if mibBuilder.loadTexts:
    heDigitalQamMIB.setRevisions(
        ("2008-07-16 03:05",
         "2008-04-18 10:55",
         "2008-02-04 18:50",
         "2007-12-17 11:50",
         "2007-10-03 17:00",
         "2007-10-02 12:00")
    )
if mibBuilder.loadTexts:
    heDigitalQamMIB.setLastUpdated("200807160305Z")
if mibBuilder.loadTexts:
    heDigitalQamMIB.setOrganization("SCTE HMS Working Group")
if mibBuilder.loadTexts:
    heDigitalQamMIB.setContactInfo("SCTE HMS Subcommittee, Chairman mailto:standards@scte.org ")
if mibBuilder.loadTexts:
    heDigitalQamMIB.setDescription("This MIB module is for representing Edge QAM equipment present in the headend (or indoor) and is supported by a SNMP agent. It defines QAM channel related configuration MIB objects associated with both QAM channel's physical and logical characteristics. qamChannelTable is optional for devices that are supporting equivalent DOCSIS MIB objects. qamConfigTable is optional and applies to devices that choose to provide logical level configuration. ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_QamMIBObjects_ObjectIdentity = ObjectIdentity
qamMIBObjects = _QamMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 3, 1, 1)
)
if mibBuilder.loadTexts:
    qamMIBObjects.setStatus("current")
if mibBuilder.loadTexts:
    qamMIBObjects.setDescription("This branch specifies the QAM MIB objects.")
_QamChannelTable_Object = MibTable
qamChannelTable = _QamChannelTable_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 3, 1, 1, 1)
)
if mibBuilder.loadTexts:
    qamChannelTable.setStatus("current")
if mibBuilder.loadTexts:
    qamChannelTable.setDescription("This table describes the configuration and attributes of each QAM channel of the QAM designated by ifIndex.")
_QamChannelEntry_Object = MibTableRow
qamChannelEntry = _QamChannelEntry_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 3, 1, 1, 1, 1)
)
qamChannelEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    qamChannelEntry.setStatus("current")
if mibBuilder.loadTexts:
    qamChannelEntry.setDescription("There is an entry in the table for each QAM channel. The index to this table is the ifIndex of each QAM channel.")
_QamChannelFrequency_Type = Unsigned32
_QamChannelFrequency_Object = MibTableColumn
qamChannelFrequency = _QamChannelFrequency_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 3, 1, 1, 1, 1, 1),
    _QamChannelFrequency_Type()
)
qamChannelFrequency.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qamChannelFrequency.setStatus("current")
if mibBuilder.loadTexts:
    qamChannelFrequency.setUnits("Hertz")
if mibBuilder.loadTexts:
    qamChannelFrequency.setDescription("The center frequency of the QAM channel.")
_QamChannelModulationFormat_Type = QAMChannelModulationFormat
_QamChannelModulationFormat_Object = MibTableColumn
qamChannelModulationFormat = _QamChannelModulationFormat_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 3, 1, 1, 1, 1, 2),
    _QamChannelModulationFormat_Type()
)
qamChannelModulationFormat.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qamChannelModulationFormat.setStatus("current")
if mibBuilder.loadTexts:
    qamChannelModulationFormat.setDescription("RF Modululation for this output QAM channel when qamChannelContWaveMode is off.")


class _QamChannelInterleaverLevel_Type(Integer32):
    """Custom type qamChannelInterleaverLevel based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("level1", 1),
          ("level2", 2))
    )


_QamChannelInterleaverLevel_Type.__name__ = "Integer32"
_QamChannelInterleaverLevel_Object = MibTableColumn
qamChannelInterleaverLevel = _QamChannelInterleaverLevel_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 3, 1, 1, 1, 1, 3),
    _QamChannelInterleaverLevel_Type()
)
qamChannelInterleaverLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qamChannelInterleaverLevel.setStatus("current")
if mibBuilder.loadTexts:
    qamChannelInterleaverLevel.setDescription("The interleaver level for FEC coding. level1 - implies interleaver level 1 level2 - implies interleaver level 2 This object is only valid when AnnexMode has the value annexB.")
_QamChannelInterleaverMode_Type = QAMChannelInterleaveMode
_QamChannelInterleaverMode_Object = MibTableColumn
qamChannelInterleaverMode = _QamChannelInterleaverMode_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 3, 1, 1, 1, 1, 4),
    _QamChannelInterleaverMode_Type()
)
qamChannelInterleaverMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qamChannelInterleaverMode.setStatus("current")
if mibBuilder.loadTexts:
    qamChannelInterleaverMode.setReference("ITU-T J.83 Annex B.")
if mibBuilder.loadTexts:
    qamChannelInterleaverMode.setDescription("The interleaving depth or operation mode of the interleaver. 'taps8Increment16': protection 5.9/4.1 usec, latency .22/.15 msec 'taps16Increment8': protection 12/8.2 usec, latency .48/.33 msec 'taps32Increment4': protection 24/16 usec, latency .98/.68 msec 'taps64Increment2': protection 47/33 usec, latency 2/1.4 msec 'taps128Increment1': protection 95/66 usec, latency 4/2.8 msec 'taps12increment17': protection 18/14 usec, latency 0.43/0.32 msec 'taps128increment2': protection 190/132 usec, latency 8/5.6 msec 'taps128increment3': protection 285/198 usec, latency 12/8.4 msec 'taps128increment4': protection 380/264 usec, latency 16/11 msec 'taps128increment5': protection 475/330 usec, latency 20/14 msec 'taps128increment6': protection 570/396 usec, latency 24/17 msec 'taps128increment7: protection 664/462 usec, latency 28/20 msec 'taps128increment8': protection 759/528 usec, latency 32/22 msec The value 'taps12increment17' is supported by EuroDOCSIS cable systems only, and the others by DOCSIS cable systems. If the QAM chammel interface is down, this object either returns the configured value, or the value of 'unknown'. The value of 'other' is returned if the interleave is known but not defined in the above list. When the qamChannelInterleaverLevel is set to 'level 1', a single interleaving depth is supported, namely 'taps128Increment1'. When the qamChannelInterleaverLevel is set to 'level2', all the other interleaving depths are also supported.")
_QamChannelPower_Type = Integer32
_QamChannelPower_Object = MibTableColumn
qamChannelPower = _QamChannelPower_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 3, 1, 1, 1, 1, 5),
    _QamChannelPower_Type()
)
qamChannelPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qamChannelPower.setStatus("current")
if mibBuilder.loadTexts:
    qamChannelPower.setUnits("0.1 dBmV")
if mibBuilder.loadTexts:
    qamChannelPower.setDescription("The output power of the QAM channel. If the QAM channel is muted, value is not valid.")


class _QamChannelSquelch_Type(Integer32):
    """Custom type qamChannelSquelch based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("unmuted", 1),
          ("muted", 2))
    )


_QamChannelSquelch_Type.__name__ = "Integer32"
_QamChannelSquelch_Object = MibTableColumn
qamChannelSquelch = _QamChannelSquelch_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 3, 1, 1, 1, 1, 6),
    _QamChannelSquelch_Type()
)
qamChannelSquelch.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qamChannelSquelch.setStatus("current")
if mibBuilder.loadTexts:
    qamChannelSquelch.setDescription("Indicates whether the QAM port is muted or not.")


class _QamChannelContWaveMode_Type(Integer32):
    """Custom type qamChannelContWaveMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("cwmOff", 1),
          ("cwmOn", 2))
    )


_QamChannelContWaveMode_Type.__name__ = "Integer32"
_QamChannelContWaveMode_Object = MibTableColumn
qamChannelContWaveMode = _QamChannelContWaveMode_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 3, 1, 1, 1, 1, 7),
    _QamChannelContWaveMode_Type()
)
qamChannelContWaveMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qamChannelContWaveMode.setStatus("current")
if mibBuilder.loadTexts:
    qamChannelContWaveMode.setDescription("Indicates whether Continuous Wave mode is enabled or not for output.")


class _QamChannelAnnexMode_Type(Integer32):
    """Custom type qamChannelAnnexMode based on Integer32"""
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
        *(("unknown", 1),
          ("other", 2),
          ("annexA", 3),
          ("annexB", 4),
          ("annexC", 5))
    )


_QamChannelAnnexMode_Type.__name__ = "Integer32"
_QamChannelAnnexMode_Object = MibTableColumn
qamChannelAnnexMode = _QamChannelAnnexMode_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 3, 1, 1, 1, 1, 8),
    _QamChannelAnnexMode_Type()
)
qamChannelAnnexMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qamChannelAnnexMode.setStatus("current")
if mibBuilder.loadTexts:
    qamChannelAnnexMode.setDescription("Specifies the ITU-T standard supported by the QAM channel annexA - standard specified by Annex A of ITU-T J.83 annexB - standard specified by Annex B of ITU-T J.83 annexC - standard specified by Annex C of ITU-T J.83 Other - other standard that may apply.")
_QamChannelCommonTable_Object = MibTable
qamChannelCommonTable = _QamChannelCommonTable_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 3, 1, 1, 2)
)
if mibBuilder.loadTexts:
    qamChannelCommonTable.setStatus("current")
if mibBuilder.loadTexts:
    qamChannelCommonTable.setDescription("This table decribes MPEG and DOCSIS characteristics that are not part of the DOCSIS-IF-MIB.")
_QamChannelCommonEntry_Object = MibTableRow
qamChannelCommonEntry = _QamChannelCommonEntry_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 3, 1, 1, 2, 1)
)
qamChannelCommonEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    qamChannelCommonEntry.setStatus("current")
if mibBuilder.loadTexts:
    qamChannelCommonEntry.setDescription("Each entry of this table describes attributes of an RF channel for both MPEG and DOCSIS QAMs.")
_QamChannelCommonOutputBw_Type = Integer32
_QamChannelCommonOutputBw_Object = MibTableColumn
qamChannelCommonOutputBw = _QamChannelCommonOutputBw_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 3, 1, 1, 2, 1, 1),
    _QamChannelCommonOutputBw_Type()
)
qamChannelCommonOutputBw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qamChannelCommonOutputBw.setStatus("current")
if mibBuilder.loadTexts:
    qamChannelCommonOutputBw.setUnits("bps")
if mibBuilder.loadTexts:
    qamChannelCommonOutputBw.setDescription("The QAM channel output bandwidth or capacity.")


class _QamChannelCommonUtilization_Type(Integer32):
    """Custom type qamChannelCommonUtilization based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, -1),
        ValueRangeConstraint(0, 1000),
    )


_QamChannelCommonUtilization_Type.__name__ = "Integer32"
_QamChannelCommonUtilization_Object = MibTableColumn
qamChannelCommonUtilization = _QamChannelCommonUtilization_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 3, 1, 1, 2, 1, 2),
    _QamChannelCommonUtilization_Type()
)
qamChannelCommonUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qamChannelCommonUtilization.setStatus("current")
if mibBuilder.loadTexts:
    qamChannelCommonUtilization.setUnits("0.1 Percent")
if mibBuilder.loadTexts:
    qamChannelCommonUtilization.setDescription("The utilization of the QAM channel in 0.1 percentage. This rate may be calculated as transport stream packets / ( transport stream packets + null packets ). If not applicable, a value of -1 is returned.")
_QamConfigTable_Object = MibTable
qamConfigTable = _QamConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 3, 1, 1, 3)
)
if mibBuilder.loadTexts:
    qamConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    qamConfigTable.setDescription("This table is designed to show the IP addresses configuration for the QAM channels, optionally UDP port range, Program Number range associated with QAM channels. Configuring these parameters is necessary when performing session-based provisioning. A session-based provisioning request must conform to the configurations in this table. The QAM channels within an QAM device may be partitioned to support multiple UDP, QAM or ProgramNo ranges. Though it's helpful to partition the QAM channels when the total number of QAM channel increases, this is not a must. This table may also be used to show the reserved UDP ports, or program numbers for special purposes instead of using default ones allowed by hardware, software, or MPEG protocol.")
_QamConfigEntry_Object = MibTableRow
qamConfigEntry = _QamConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 3, 1, 1, 3, 1)
)
qamConfigEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "SCTE-HMS-QAM-MIB", "qamConfigIndex"),
)
if mibBuilder.loadTexts:
    qamConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    qamConfigEntry.setDescription("Each entry corresponds to the configuration of a QAM channel range.")
_QamConfigIndex_Type = Unsigned32
_QamConfigIndex_Object = MibTableColumn
qamConfigIndex = _QamConfigIndex_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 3, 1, 1, 3, 1, 1),
    _QamConfigIndex_Type()
)
qamConfigIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    qamConfigIndex.setStatus("current")
if mibBuilder.loadTexts:
    qamConfigIndex.setDescription("The table index.")


class _QamConfigQamChannelIdMin_Type(Integer32):
    """Custom type qamConfigQamChannelIdMin based on Integer32"""
    defaultValue = 1


_QamConfigQamChannelIdMin_Type.__name__ = "Integer32"
_QamConfigQamChannelIdMin_Object = MibTableColumn
qamConfigQamChannelIdMin = _QamConfigQamChannelIdMin_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 3, 1, 1, 3, 1, 2),
    _QamConfigQamChannelIdMin_Type()
)
qamConfigQamChannelIdMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qamConfigQamChannelIdMin.setStatus("current")
if mibBuilder.loadTexts:
    qamConfigQamChannelIdMin.setDescription("QAMChannelId maybe within a line card or global depending on entPhysicalIndex.")
_QamConfigQamChannelIdMax_Type = Integer32
_QamConfigQamChannelIdMax_Object = MibTableColumn
qamConfigQamChannelIdMax = _QamConfigQamChannelIdMax_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 3, 1, 1, 3, 1, 3),
    _QamConfigQamChannelIdMax_Type()
)
qamConfigQamChannelIdMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qamConfigQamChannelIdMax.setStatus("current")
if mibBuilder.loadTexts:
    qamConfigQamChannelIdMax.setDescription("QAMChannelId maybe within a line card or global depending on entPhysicalIndex.")


class _QamConfigIPAddrType_Type(InetAddressType):
    """Custom type qamConfigIPAddrType based on InetAddressType"""
    defaultValue = 1


_QamConfigIPAddrType_Type.__name__ = "InetAddressType"
_QamConfigIPAddrType_Object = MibTableColumn
qamConfigIPAddrType = _QamConfigIPAddrType_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 3, 1, 1, 3, 1, 4),
    _QamConfigIPAddrType_Type()
)
qamConfigIPAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qamConfigIPAddrType.setStatus("current")
if mibBuilder.loadTexts:
    qamConfigIPAddrType.setDescription("The type of the program destination address as defined by inetAddressType. The default value is 1 for ipv4(1)")
_QamConfigIPAddr_Type = InetAddress
_QamConfigIPAddr_Object = MibTableColumn
qamConfigIPAddr = _QamConfigIPAddr_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 3, 1, 1, 3, 1, 5),
    _QamConfigIPAddr_Type()
)
qamConfigIPAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qamConfigIPAddr.setStatus("current")
if mibBuilder.loadTexts:
    qamConfigIPAddr.setDescription("IP address of the QAM channel.")


class _QamConfigUdpPortRangeMin_Type(Integer32):
    """Custom type qamConfigUdpPortRangeMin based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_QamConfigUdpPortRangeMin_Type.__name__ = "Integer32"
_QamConfigUdpPortRangeMin_Object = MibTableColumn
qamConfigUdpPortRangeMin = _QamConfigUdpPortRangeMin_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 3, 1, 1, 3, 1, 6),
    _QamConfigUdpPortRangeMin_Type()
)
qamConfigUdpPortRangeMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qamConfigUdpPortRangeMin.setStatus("current")
if mibBuilder.loadTexts:
    qamConfigUdpPortRangeMin.setDescription("The lowest UDP port of the UDP port range that can be used on this QAM channel.")


class _QamConfigUdpPortRangeMax_Type(Integer32):
    """Custom type qamConfigUdpPortRangeMax based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_QamConfigUdpPortRangeMax_Type.__name__ = "Integer32"
_QamConfigUdpPortRangeMax_Object = MibTableColumn
qamConfigUdpPortRangeMax = _QamConfigUdpPortRangeMax_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 3, 1, 1, 3, 1, 7),
    _QamConfigUdpPortRangeMax_Type()
)
qamConfigUdpPortRangeMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qamConfigUdpPortRangeMax.setStatus("current")
if mibBuilder.loadTexts:
    qamConfigUdpPortRangeMax.setDescription("The highest UDP port of the UDP port range that can be used on this QAM channel.")


class _QamConfigOutputProgNoMin_Type(Integer32):
    """Custom type qamConfigOutputProgNoMin based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_QamConfigOutputProgNoMin_Type.__name__ = "Integer32"
_QamConfigOutputProgNoMin_Object = MibTableColumn
qamConfigOutputProgNoMin = _QamConfigOutputProgNoMin_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 3, 1, 1, 3, 1, 8),
    _QamConfigOutputProgNoMin_Type()
)
qamConfigOutputProgNoMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qamConfigOutputProgNoMin.setStatus("current")
if mibBuilder.loadTexts:
    qamConfigOutputProgNoMin.setDescription("The lowest MPEG output program number that can be used on the QAM channel.")


class _QamConfigOutputProgNoMax_Type(Integer32):
    """Custom type qamConfigOutputProgNoMax based on Integer32"""
    defaultValue = 255

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_QamConfigOutputProgNoMax_Type.__name__ = "Integer32"
_QamConfigOutputProgNoMax_Object = MibTableColumn
qamConfigOutputProgNoMax = _QamConfigOutputProgNoMax_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 3, 1, 1, 3, 1, 9),
    _QamConfigOutputProgNoMax_Type()
)
qamConfigOutputProgNoMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    qamConfigOutputProgNoMax.setStatus("current")
if mibBuilder.loadTexts:
    qamConfigOutputProgNoMax.setDescription("The highest MPEG output program number that can be used on the QAM channel.")
_QamMIBConformance_ObjectIdentity = ObjectIdentity
qamMIBConformance = _QamMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 3, 1, 2)
)
if mibBuilder.loadTexts:
    qamMIBConformance.setStatus("current")
if mibBuilder.loadTexts:
    qamMIBConformance.setDescription("This branch describes the different QAM MIB object groups and the different level of compliance.")
_QamMIBCompliances_ObjectIdentity = ObjectIdentity
qamMIBCompliances = _QamMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 3, 1, 2, 1)
)
if mibBuilder.loadTexts:
    qamMIBCompliances.setStatus("current")
if mibBuilder.loadTexts:
    qamMIBCompliances.setDescription("The different levels of compliance to the QAM MIB.")
_QamMIBGroups_ObjectIdentity = ObjectIdentity
qamMIBGroups = _QamMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 3, 1, 2, 2)
)
if mibBuilder.loadTexts:
    qamMIBGroups.setStatus("current")
if mibBuilder.loadTexts:
    qamMIBGroups.setDescription("The QAM MIB object groups.")

# Managed Objects groups

qamMpegDocsisCommonGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 3, 1, 2, 2, 1)
)
qamMpegDocsisCommonGroup.setObjects(
      *(("SCTE-HMS-QAM-MIB", "qamChannelCommonOutputBw"),
        ("SCTE-HMS-QAM-MIB", "qamChannelCommonUtilization"))
)
if mibBuilder.loadTexts:
    qamMpegDocsisCommonGroup.setStatus("current")
if mibBuilder.loadTexts:
    qamMpegDocsisCommonGroup.setDescription("These objects are not covered by any DOCSIS MIB. It is legitimate for a DOCSIS QAM to support them.")

qamChannelGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 3, 1, 2, 2, 2)
)
qamChannelGroup.setObjects(
      *(("SCTE-HMS-QAM-MIB", "qamChannelFrequency"),
        ("SCTE-HMS-QAM-MIB", "qamChannelModulationFormat"),
        ("SCTE-HMS-QAM-MIB", "qamChannelInterleaverLevel"),
        ("SCTE-HMS-QAM-MIB", "qamChannelInterleaverMode"),
        ("SCTE-HMS-QAM-MIB", "qamChannelPower"),
        ("SCTE-HMS-QAM-MIB", "qamChannelSquelch"),
        ("SCTE-HMS-QAM-MIB", "qamChannelContWaveMode"),
        ("SCTE-HMS-QAM-MIB", "qamChannelAnnexMode"))
)
if mibBuilder.loadTexts:
    qamChannelGroup.setStatus("current")
if mibBuilder.loadTexts:
    qamChannelGroup.setDescription("The objects characterizing the RF channel and that may be supported by an equivalent DOCSIS MIB object.")

qamConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 3, 1, 2, 2, 3)
)
qamConfigGroup.setObjects(
      *(("SCTE-HMS-QAM-MIB", "qamConfigQamChannelIdMin"),
        ("SCTE-HMS-QAM-MIB", "qamConfigQamChannelIdMax"),
        ("SCTE-HMS-QAM-MIB", "qamConfigIPAddrType"),
        ("SCTE-HMS-QAM-MIB", "qamConfigIPAddr"),
        ("SCTE-HMS-QAM-MIB", "qamConfigUdpPortRangeMin"),
        ("SCTE-HMS-QAM-MIB", "qamConfigUdpPortRangeMax"),
        ("SCTE-HMS-QAM-MIB", "qamConfigOutputProgNoMin"),
        ("SCTE-HMS-QAM-MIB", "qamConfigOutputProgNoMax"))
)
if mibBuilder.loadTexts:
    qamConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    qamConfigGroup.setDescription("QAM configuration objects.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

qamSupport = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 3, 1, 2, 1, 1)
)
qamSupport.setObjects(
      *(("SCTE-HMS-QAM-MIB", "qamChannelGroup"),
        ("SCTE-HMS-QAM-MIB", "qamConfigGroup"))
)
if mibBuilder.loadTexts:
    qamSupport.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    qamSupport.setDescription("These objects describe the support level for QAM.")

docsisSupport = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 3, 1, 2, 1, 2)
)
docsisSupport.setObjects(
    ("SCTE-HMS-QAM-MIB", "qamMpegDocsisCommonGroup")
)
if mibBuilder.loadTexts:
    docsisSupport.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    docsisSupport.setDescription("These objects are not covered by any DOCSIS MIB, but they would need to be supported by a DOCSIS EQAM.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "SCTE-HMS-QAM-MIB",
    **{"heDigitalQamMIB": heDigitalQamMIB,
       "qamMIBObjects": qamMIBObjects,
       "qamChannelTable": qamChannelTable,
       "qamChannelEntry": qamChannelEntry,
       "qamChannelFrequency": qamChannelFrequency,
       "qamChannelModulationFormat": qamChannelModulationFormat,
       "qamChannelInterleaverLevel": qamChannelInterleaverLevel,
       "qamChannelInterleaverMode": qamChannelInterleaverMode,
       "qamChannelPower": qamChannelPower,
       "qamChannelSquelch": qamChannelSquelch,
       "qamChannelContWaveMode": qamChannelContWaveMode,
       "qamChannelAnnexMode": qamChannelAnnexMode,
       "qamChannelCommonTable": qamChannelCommonTable,
       "qamChannelCommonEntry": qamChannelCommonEntry,
       "qamChannelCommonOutputBw": qamChannelCommonOutputBw,
       "qamChannelCommonUtilization": qamChannelCommonUtilization,
       "qamConfigTable": qamConfigTable,
       "qamConfigEntry": qamConfigEntry,
       "qamConfigIndex": qamConfigIndex,
       "qamConfigQamChannelIdMin": qamConfigQamChannelIdMin,
       "qamConfigQamChannelIdMax": qamConfigQamChannelIdMax,
       "qamConfigIPAddrType": qamConfigIPAddrType,
       "qamConfigIPAddr": qamConfigIPAddr,
       "qamConfigUdpPortRangeMin": qamConfigUdpPortRangeMin,
       "qamConfigUdpPortRangeMax": qamConfigUdpPortRangeMax,
       "qamConfigOutputProgNoMin": qamConfigOutputProgNoMin,
       "qamConfigOutputProgNoMax": qamConfigOutputProgNoMax,
       "qamMIBConformance": qamMIBConformance,
       "qamMIBCompliances": qamMIBCompliances,
       "qamSupport": qamSupport,
       "docsisSupport": docsisSupport,
       "qamMIBGroups": qamMIBGroups,
       "qamMpegDocsisCommonGroup": qamMpegDocsisCommonGroup,
       "qamChannelGroup": qamChannelGroup,
       "qamConfigGroup": qamConfigGroup}
)
