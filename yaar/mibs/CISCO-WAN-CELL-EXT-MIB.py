# SNMP MIB module (CISCO-WAN-CELL-EXT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WAN-CELL-EXT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:18:58 2026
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

(C3gServiceCapability,) = mibBuilder.importSymbols(
    "CISCO-WAN-3G-MIB",
    "C3gServiceCapability")

(entPhysicalIndex,
 entPhysicalName) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalIndex",
    "entPhysicalName")

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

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

ciscoWanCellExtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 817)
)
if mibBuilder.loadTexts:
    ciscoWanCellExtMIB.setRevisions(
        ("2014-03-05 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoWanCellExtMIB.setLastUpdated("201403050000Z")
if mibBuilder.loadTexts:
    ciscoWanCellExtMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoWanCellExtMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-3g@cisco.com cs-4g@cisco.com")
if mibBuilder.loadTexts:
    ciscoWanCellExtMIB.setDescription("This MIB module is an extension of CISCO-WAN-3G-MIB.my, and it provides network management support for Cisco cellular WAN 4G/LTE products. *** ABBREVIATIONS, ACRONYMS, AND SYMBOLS *** AMBR - Aggregate Maximum Bit Rate APN - Access Point Name ARP - Allocation and Retention Priority CQI - Channel Quality Indicator eNodeB - Evolved Node B EPS - Evolved Packet System E-UTRAN - Evolved Universal Terrestrial Radio Access GBR - Guaranteed Bit Rate LTE - Long Term Evolution MBR - Maximum Bit Rate PCRF - Policy and Charging Rules Function PDN - Packet Data Network QCI - QoS Class Identifier QOS - Quality of Service RF - Radio Frequency RSRP - Reference Signal Receive Power RSRQ - Reference Signal Receive Quality SINR - Signal-to-Interference plus Noise Ratio SNR - Signal-to-Noise Ratio UE - User Equipment")


# Types definitions


# TEXTUAL-CONVENTIONS



class CiscoWanCellExtProtocolType(TextualConvention, Integer32):
    status = "current"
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
          ("ipv4", 2),
          ("ppp", 3),
          ("ipv6", 4),
          ("ipv4V6", 5))
    )

    if mibBuilder.loadTexts:
        description = "Generic PDN type."


class CiscoWanCellExtRsrp(TextualConvention, Integer32):
    status = "current"
    displayHint = "d"
    if mibBuilder.loadTexts:
        description = "Reference signal received power (RSRP) is defined as the linear average over the power contributions and measured in dBm. The reporting range of RSRP is defined per LTE standard with 1 dBm resolution."


class CiscoWanCellExtRsrq(TextualConvention, Integer32):
    status = "current"
    displayHint = "d-1"
    if mibBuilder.loadTexts:
        description = "Reference Signal Received Quality (RSRQ) is defined as the ratio NxRSRP over (E-UTRAN carrier RSSI) and measured in dB. The reporting range of RSRQ is defined per LTE standard with 0.5 dB resolution."


class CiscoWanCellExtCqiIndex(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    if mibBuilder.loadTexts:
        description = "Channel Quality indicator reported to eNodeB which directly translates to Modulation Coding Scheme selected."


class CiscoWanCellExtSNR(TextualConvention, Integer32):
    status = "current"
    displayHint = "d-1"
    if mibBuilder.loadTexts:
        description = "Signal-to-Noise power Ratio (SNR) is defined as the ratio of signal power to the noise power, measured in dB. It determines the downlink throughput for the UE."


class CiscoWanCellExtSINR(TextualConvention, Integer32):
    status = "current"
    displayHint = "d-1"
    if mibBuilder.loadTexts:
        description = "Signal to Interference plus Noise Ratio is the power at the receiver due to the required signal, divided by the power due to noise and interference measured in dB. It is used as a measure of signal quality."


# MIB Managed Objects in the order of their OIDs

_CiscoWanCellExtMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoWanCellExtMIBNotifs = _CiscoWanCellExtMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 0)
)
_CiscoWanCellExtMIBObjects_ObjectIdentity = ObjectIdentity
ciscoWanCellExtMIBObjects = _CiscoWanCellExtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1)
)
_CiscoWanCellExtLte_ObjectIdentity = ObjectIdentity
ciscoWanCellExtLte = _CiscoWanCellExtLte_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1)
)
_CwceLteRadio_ObjectIdentity = ObjectIdentity
cwceLteRadio = _CwceLteRadio_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 1)
)
_CwceLteRadioTable_Object = MibTable
cwceLteRadioTable = _CwceLteRadioTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cwceLteRadioTable.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteRadioTable.setDescription("This table contains entPhysicalTable entries which are capable of providing operational Cellular 4G/LTE Radio signal parameters and administrative notification information.")
_CwceLteRadioEntry_Object = MibTableRow
cwceLteRadioEntry = _CwceLteRadioEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 1, 1, 1)
)
cwceLteRadioEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cwceLteRadioEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteRadioEntry.setDescription("An entry contains management information of Cellular 4G/LTE Radio signal parameters and notification information. An entry of this table is created if an entity capable of providing operational Cellular 4G/LTE Radio signal parameters and administrative notification information is detected by the agent. An entry of this table is deleted by the agent if the corresponding entry in entPhysicalTable is removed.")
_CwceLteCurrRsrp_Type = CiscoWanCellExtRsrp
_CwceLteCurrRsrp_Object = MibTableColumn
cwceLteCurrRsrp = _CwceLteCurrRsrp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 1, 1, 1, 1),
    _CwceLteCurrRsrp_Type()
)
cwceLteCurrRsrp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwceLteCurrRsrp.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteCurrRsrp.setUnits("dBm")
if mibBuilder.loadTexts:
    cwceLteCurrRsrp.setDescription("This object indicates the LTE RSRP value reported by the modem.")
_CwceLteCurrRsrq_Type = CiscoWanCellExtRsrq
_CwceLteCurrRsrq_Object = MibTableColumn
cwceLteCurrRsrq = _CwceLteCurrRsrq_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 1, 1, 1, 2),
    _CwceLteCurrRsrq_Type()
)
cwceLteCurrRsrq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwceLteCurrRsrq.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteCurrRsrq.setUnits("dB")
if mibBuilder.loadTexts:
    cwceLteCurrRsrq.setDescription("This object indicates the LTE RSRQ value reported by the modem.")
_CwceLteCurrSnr_Type = CiscoWanCellExtSNR
_CwceLteCurrSnr_Object = MibTableColumn
cwceLteCurrSnr = _CwceLteCurrSnr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 1, 1, 1, 3),
    _CwceLteCurrSnr_Type()
)
cwceLteCurrSnr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwceLteCurrSnr.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteCurrSnr.setUnits("dB")
if mibBuilder.loadTexts:
    cwceLteCurrSnr.setDescription("This object indicates the LTE SNR value reported by the modem.")
_CwceLteCurrSinr_Type = CiscoWanCellExtSINR
_CwceLteCurrSinr_Object = MibTableColumn
cwceLteCurrSinr = _CwceLteCurrSinr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 1, 1, 1, 4),
    _CwceLteCurrSinr_Type()
)
cwceLteCurrSinr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwceLteCurrSinr.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteCurrSinr.setUnits("dB")
if mibBuilder.loadTexts:
    cwceLteCurrSinr.setDescription("This object indicates the LTE SINR value measured in decibels (dB) reported by the modem.")
_CwceLteCurrCqiIndex_Type = CiscoWanCellExtCqiIndex
_CwceLteCurrCqiIndex_Object = MibTableColumn
cwceLteCurrCqiIndex = _CwceLteCurrCqiIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 1, 1, 1, 5),
    _CwceLteCurrCqiIndex_Type()
)
cwceLteCurrCqiIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwceLteCurrCqiIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteCurrCqiIndex.setDescription("This object indicates he LTE CQI Index reported by the modem.")
_CwceLteCurrOperatingBand_Type = Unsigned32
_CwceLteCurrOperatingBand_Object = MibTableColumn
cwceLteCurrOperatingBand = _CwceLteCurrOperatingBand_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 1, 1, 1, 6),
    _CwceLteCurrOperatingBand_Type()
)
cwceLteCurrOperatingBand.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwceLteCurrOperatingBand.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteCurrOperatingBand.setDescription("This object indicates the E-UTRAN Operating Band reported by the modem.")
_CwceLteNotifRsrp_Type = CiscoWanCellExtRsrp
_CwceLteNotifRsrp_Object = MibTableColumn
cwceLteNotifRsrp = _CwceLteNotifRsrp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 1, 1, 1, 7),
    _CwceLteNotifRsrp_Type()
)
cwceLteNotifRsrp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwceLteNotifRsrp.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteNotifRsrp.setDescription("This object indicates the LTE RSRP value reported by the modem which triggered the most recent cwceLteRsrpOnsetNotif or cwceLteRsrpAbateNotif notification.")
_CwceLteNotifRsrq_Type = CiscoWanCellExtRsrq
_CwceLteNotifRsrq_Object = MibTableColumn
cwceLteNotifRsrq = _CwceLteNotifRsrq_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 1, 1, 1, 8),
    _CwceLteNotifRsrq_Type()
)
cwceLteNotifRsrq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwceLteNotifRsrq.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteNotifRsrq.setDescription("This object indicates the LTE RSRP value reported by the modem which triggered the most recent cwceLteRsrqOnsetNotif or cwceLteRsrqAbateNotif notification.")
_CwceLteRsrpOnsetNotifThreshold_Type = CiscoWanCellExtRsrp
_CwceLteRsrpOnsetNotifThreshold_Object = MibTableColumn
cwceLteRsrpOnsetNotifThreshold = _CwceLteRsrpOnsetNotifThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 1, 1, 1, 9),
    _CwceLteRsrpOnsetNotifThreshold_Type()
)
cwceLteRsrpOnsetNotifThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwceLteRsrpOnsetNotifThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteRsrpOnsetNotifThreshold.setUnits("dBm")
if mibBuilder.loadTexts:
    cwceLteRsrpOnsetNotifThreshold.setDescription("This object specifies the RSRP onset threshold value. If the value of cwceLteCurrRsrp goes below the threshold and the service bit in cwceLteRsrpOnsetNotifFlag is set, the cwceLteRsrqOnsetNotif notification for that service will be sent. The absolute value of cwceLteRsrpAbateNotifThreshold should be less than or equal to the absolute value of cwceLteRsrpOnsetNotifThreshold (|cwceLteRsrpAbateNotifThreshold| <= |cwceLteRsrpOnsetNotifThreshold|).")
_CwceLteRsrpAbateNotifThreshold_Type = CiscoWanCellExtRsrp
_CwceLteRsrpAbateNotifThreshold_Object = MibTableColumn
cwceLteRsrpAbateNotifThreshold = _CwceLteRsrpAbateNotifThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 1, 1, 1, 10),
    _CwceLteRsrpAbateNotifThreshold_Type()
)
cwceLteRsrpAbateNotifThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwceLteRsrpAbateNotifThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteRsrpAbateNotifThreshold.setUnits("dBm")
if mibBuilder.loadTexts:
    cwceLteRsrpAbateNotifThreshold.setDescription("This object specifies the RSRP abate threshold value. If the value of cwceLteCurrRsrp goes above the threshold and the service bit in cwceLteRsrpOnsetNotifFlag is set, the cwceLteRsrpAbateNotif notification for that service will be sent. The absolute value of cwceLteRsrpAbateNotifThreshold should be less than or equal to the absolute value of cwceLteRsrpOnsetNotifThreshold (|cwceLteRsrpAbateNotifThreshold| <= |cwceLteRsrpOnsetNotifThreshold|).")
_CwceLteRsrqOnsetNotifThreshold_Type = CiscoWanCellExtRsrq
_CwceLteRsrqOnsetNotifThreshold_Object = MibTableColumn
cwceLteRsrqOnsetNotifThreshold = _CwceLteRsrqOnsetNotifThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 1, 1, 1, 11),
    _CwceLteRsrqOnsetNotifThreshold_Type()
)
cwceLteRsrqOnsetNotifThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwceLteRsrqOnsetNotifThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteRsrqOnsetNotifThreshold.setUnits("dB")
if mibBuilder.loadTexts:
    cwceLteRsrqOnsetNotifThreshold.setDescription("This object specifies the RSRQ onset threshold value. If the value of cwceLteCurrRsrq goes below the threshold and the service bit in cwceLteRsrqOnsetNotifFlag is set, the cwceLteRsrqOnsetNotif notification for that service will be sent. The absolute value of cwceLteRsrqAbateNotifThreshold should be less than or equal to the absolute value of cwceLteRsrqOnsetNotifThreshold (|cwceLteRsrqAbateNotifThreshold| <= |cwceLteRsrqOnsetNotifThreshold|).")
_CwceLteRsrqAbateNotifThreshold_Type = CiscoWanCellExtRsrq
_CwceLteRsrqAbateNotifThreshold_Object = MibTableColumn
cwceLteRsrqAbateNotifThreshold = _CwceLteRsrqAbateNotifThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 1, 1, 1, 12),
    _CwceLteRsrqAbateNotifThreshold_Type()
)
cwceLteRsrqAbateNotifThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwceLteRsrqAbateNotifThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteRsrqAbateNotifThreshold.setUnits("dB")
if mibBuilder.loadTexts:
    cwceLteRsrqAbateNotifThreshold.setDescription("This object specifies the RSRQ abate threshold value. If the value of cwceLteCurrRsrq goes above the threshold and the service bit in cwceLteRsrqOnsetNotifFlag is set, the cwceLteRsrqAbateNotif notification for that service will be sent. The absolute value of cwceLteRsrqAbateNotifThreshold should be less than or equal to the absolute value of cwceLteRsrqOnsetNotifThreshold (|cwceLteRsrqAbateNotifThreshold| <= |cwceLteRsrqOnsetNotifThreshold|).")
_CwceLteRsrpOnsetNotifFlag_Type = C3gServiceCapability
_CwceLteRsrpOnsetNotifFlag_Object = MibTableColumn
cwceLteRsrpOnsetNotifFlag = _CwceLteRsrpOnsetNotifFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 1, 1, 1, 13),
    _CwceLteRsrpOnsetNotifFlag_Type()
)
cwceLteRsrpOnsetNotifFlag.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwceLteRsrpOnsetNotifFlag.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteRsrpOnsetNotifFlag.setDescription("This object specifies the flag bitmap to control the generation of notification cwceLteRsrpOnsetNotif. Each bit represents a service as defined in C3gServiceCapability, set the bit value to 1 to enable (and 0 to disable) the generation of notification cwceLteRsrpOnsetNotif for that service. The default value of this object is all bits are 0. Notifications are not generated in technology modes where RSRP is not relevant.")
_CwceLteRsrpAbateNotifFlag_Type = C3gServiceCapability
_CwceLteRsrpAbateNotifFlag_Object = MibTableColumn
cwceLteRsrpAbateNotifFlag = _CwceLteRsrpAbateNotifFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 1, 1, 1, 14),
    _CwceLteRsrpAbateNotifFlag_Type()
)
cwceLteRsrpAbateNotifFlag.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwceLteRsrpAbateNotifFlag.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteRsrpAbateNotifFlag.setDescription("This object specifies the flag bitmap to control the generation of notification cwceLteRsrpAbateNotif. Each bit represents a service as defined in C3gServiceCapability, set the bit value to 1 to enable (and 0 to disable) the generation of notification cwceLteRsrpAbateNotif for that service. The default value of this object is all bits are 0. Notifications are not generated in technology modes where RSRP is not relevant.")
_CwceLteRsrqOnsetNotifFlag_Type = C3gServiceCapability
_CwceLteRsrqOnsetNotifFlag_Object = MibTableColumn
cwceLteRsrqOnsetNotifFlag = _CwceLteRsrqOnsetNotifFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 1, 1, 1, 15),
    _CwceLteRsrqOnsetNotifFlag_Type()
)
cwceLteRsrqOnsetNotifFlag.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwceLteRsrqOnsetNotifFlag.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteRsrqOnsetNotifFlag.setDescription("This object specifies the flag bitmap to control the generation of notification cwceLteRsrqOnsetNotif. Each bit represents a service as defined in C3gServiceCapability, set the bit value to 1 to enable (and 0 to disable) the generation of notification cwceLteRsrqOnsetNotif for that service. The default value of this object is all bits are 0. Notifications are not generated in technology modes where RSRQ is not relevant.")
_CwceLteRsrqAbateNotifFlag_Type = C3gServiceCapability
_CwceLteRsrqAbateNotifFlag_Object = MibTableColumn
cwceLteRsrqAbateNotifFlag = _CwceLteRsrqAbateNotifFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 1, 1, 1, 16),
    _CwceLteRsrqAbateNotifFlag_Type()
)
cwceLteRsrqAbateNotifFlag.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwceLteRsrqAbateNotifFlag.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteRsrqAbateNotifFlag.setDescription("This object specifies the flag bitmap to control the generation of notification cwceLteRsrqAbateNotif. Each bit represents a service as defined in C3gServiceCapability, set the bit value to 1 to enable (and 0 to disable) the generation of notification cwceLteRsrqAbateNotif for that service. The default value of this object is all bits are 0. Notifications are not generated in technology modes where RSRQ is not relevant.")
_CwceLteRadioHistory_ObjectIdentity = ObjectIdentity
cwceLteRadioHistory = _CwceLteRadioHistory_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 1, 2)
)
_CwceLteRadioHistoryRsrpTable_Object = MibTable
cwceLteRadioHistoryRsrpTable = _CwceLteRadioHistoryRsrpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cwceLteRadioHistoryRsrpTable.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteRadioHistoryRsrpTable.setDescription("This table contains Cellular 4G/LTE RSRP history. The history of RSRP are carried in an octet of string. Each octet in the octet string has a value from 40 to 140 and the 150 value is reserved to indicate an uninitialized (Invalid) value. The format of the octet string with n octets is as following: [ octet 0 is latest, octet 1 is latest-1, . . octet n-2 is oldest-1, octet n-1 is oldest ] To convert the provided value into dBm the following formula should be used: dBm = (-1)*value")
_CwceLteRadioHistoryRsrpEntry_Object = MibTableRow
cwceLteRadioHistoryRsrpEntry = _CwceLteRadioHistoryRsrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 1, 2, 1, 1)
)
cwceLteRadioHistoryRsrpEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cwceLteRadioHistoryRsrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteRadioHistoryRsrpEntry.setDescription("An entry contains management information of Cellular 4G/LTE RSRP Radio history parameters. An entry of this table is created if an entity capable of providing operational Cellular 4G/LTE RSRP Radio history is detected by the agent. An entry of this table is deleted by the agent if the corresponding entry in entPhysicalTable is removed.")


class _CwceLteRadioHistoryRsrpPerSecond_Type(OctetString):
    """Custom type cwceLteRadioHistoryRsrpPerSecond based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(60, 60),
    )
    fixed_length = 60


_CwceLteRadioHistoryRsrpPerSecond_Type.__name__ = "OctetString"
_CwceLteRadioHistoryRsrpPerSecond_Object = MibTableColumn
cwceLteRadioHistoryRsrpPerSecond = _CwceLteRadioHistoryRsrpPerSecond_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 1, 2, 1, 1, 1),
    _CwceLteRadioHistoryRsrpPerSecond_Type()
)
cwceLteRadioHistoryRsrpPerSecond.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwceLteRadioHistoryRsrpPerSecond.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteRadioHistoryRsrpPerSecond.setUnits("-dBm")
if mibBuilder.loadTexts:
    cwceLteRadioHistoryRsrpPerSecond.setDescription("This object indicates per-second RSRP history. It contains a per-second history of RSRP values for the last 60 seconds.")


class _CwceLteRadioHistoryRsrpPerMinute_Type(OctetString):
    """Custom type cwceLteRadioHistoryRsrpPerMinute based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(60, 60),
    )
    fixed_length = 60


_CwceLteRadioHistoryRsrpPerMinute_Type.__name__ = "OctetString"
_CwceLteRadioHistoryRsrpPerMinute_Object = MibTableColumn
cwceLteRadioHistoryRsrpPerMinute = _CwceLteRadioHistoryRsrpPerMinute_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 1, 2, 1, 1, 2),
    _CwceLteRadioHistoryRsrpPerMinute_Type()
)
cwceLteRadioHistoryRsrpPerMinute.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwceLteRadioHistoryRsrpPerMinute.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteRadioHistoryRsrpPerMinute.setUnits("-dBm")
if mibBuilder.loadTexts:
    cwceLteRadioHistoryRsrpPerMinute.setDescription("This object indicates per-minute weakest RSRP value history. It contains a per-minute history of weakest RSRP values for the last 60 minutes. The octet in the string is the weakest RSRP value measured in a minute interval.")


class _CwceLteRadioHistoryRsrpPerHour_Type(OctetString):
    """Custom type cwceLteRadioHistoryRsrpPerHour based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(72, 72),
    )
    fixed_length = 72


_CwceLteRadioHistoryRsrpPerHour_Type.__name__ = "OctetString"
_CwceLteRadioHistoryRsrpPerHour_Object = MibTableColumn
cwceLteRadioHistoryRsrpPerHour = _CwceLteRadioHistoryRsrpPerHour_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 1, 2, 1, 1, 3),
    _CwceLteRadioHistoryRsrpPerHour_Type()
)
cwceLteRadioHistoryRsrpPerHour.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwceLteRadioHistoryRsrpPerHour.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteRadioHistoryRsrpPerHour.setUnits("-dBm")
if mibBuilder.loadTexts:
    cwceLteRadioHistoryRsrpPerHour.setDescription("This object indicates per-hour weakest RSRP value history. It contains a per-hour history of weakest RSRP values for the last 72 hours. The octet in the string is the weakest RSRP value measured in an hour interval.")
_CwceLteRadioHistoryRsrqTable_Object = MibTable
cwceLteRadioHistoryRsrqTable = _CwceLteRadioHistoryRsrqTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cwceLteRadioHistoryRsrqTable.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteRadioHistoryRsrqTable.setDescription("This table contains Cellular 4G/LTE RSRQ history. The history of RSRQ are carried in an octet of string. Each octet in the octet string has a value from 3 to 20 and the 25 value is reserved to indicate an uninitialized (Invalid) value. The format of the octet string with n octets is as following: [ octet 0 is latest, octet 1 is latest-1, . . octet n-2 is oldest-1, octet n-1 is oldest ] To convert the provided value into dB the following formula should be used: dB = (-1)*value")
_CwceLteRadioHistoryRsrqEntry_Object = MibTableRow
cwceLteRadioHistoryRsrqEntry = _CwceLteRadioHistoryRsrqEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 1, 2, 2, 1)
)
cwceLteRadioHistoryRsrqEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cwceLteRadioHistoryRsrqEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteRadioHistoryRsrqEntry.setDescription("An entry contains management information of Cellular 4G/LTE RSRQ Radio history parameters. An entry of this table is created if an entity capable of providing operational Cellular 4G/LTE RSRQ Radio history is detected by the agent. An entry of this table is deleted by the agent if the corresponding entry in entPhysicalTable is removed.")


class _CwceLteRadioHistoryRsrqPerSecond_Type(OctetString):
    """Custom type cwceLteRadioHistoryRsrqPerSecond based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(60, 60),
    )
    fixed_length = 60


_CwceLteRadioHistoryRsrqPerSecond_Type.__name__ = "OctetString"
_CwceLteRadioHistoryRsrqPerSecond_Object = MibTableColumn
cwceLteRadioHistoryRsrqPerSecond = _CwceLteRadioHistoryRsrqPerSecond_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 1, 2, 2, 1, 1),
    _CwceLteRadioHistoryRsrqPerSecond_Type()
)
cwceLteRadioHistoryRsrqPerSecond.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwceLteRadioHistoryRsrqPerSecond.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteRadioHistoryRsrqPerSecond.setUnits("-dB")
if mibBuilder.loadTexts:
    cwceLteRadioHistoryRsrqPerSecond.setDescription("This object indicates per-second RSRQ history. It contains a per-second history of RSRQ values for the last 60 seconds.")


class _CwceLteRadioHistoryRsrqPerMinute_Type(OctetString):
    """Custom type cwceLteRadioHistoryRsrqPerMinute based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(60, 60),
    )
    fixed_length = 60


_CwceLteRadioHistoryRsrqPerMinute_Type.__name__ = "OctetString"
_CwceLteRadioHistoryRsrqPerMinute_Object = MibTableColumn
cwceLteRadioHistoryRsrqPerMinute = _CwceLteRadioHistoryRsrqPerMinute_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 1, 2, 2, 1, 2),
    _CwceLteRadioHistoryRsrqPerMinute_Type()
)
cwceLteRadioHistoryRsrqPerMinute.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwceLteRadioHistoryRsrqPerMinute.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteRadioHistoryRsrqPerMinute.setUnits("-dB")
if mibBuilder.loadTexts:
    cwceLteRadioHistoryRsrqPerMinute.setDescription("This object indicates per-minute weakest RSRQ value history. It contains a per-minute history of weakest RSRQ values for the last 60 minutes. The octet in the string is the weakest RSRQ value measured in a minute interval.")


class _CwceLteRadioHistoryRsrqPerHour_Type(OctetString):
    """Custom type cwceLteRadioHistoryRsrqPerHour based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(72, 72),
    )
    fixed_length = 72


_CwceLteRadioHistoryRsrqPerHour_Type.__name__ = "OctetString"
_CwceLteRadioHistoryRsrqPerHour_Object = MibTableColumn
cwceLteRadioHistoryRsrqPerHour = _CwceLteRadioHistoryRsrqPerHour_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 1, 2, 2, 1, 3),
    _CwceLteRadioHistoryRsrqPerHour_Type()
)
cwceLteRadioHistoryRsrqPerHour.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwceLteRadioHistoryRsrqPerHour.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteRadioHistoryRsrqPerHour.setUnits("-dB")
if mibBuilder.loadTexts:
    cwceLteRadioHistoryRsrqPerHour.setDescription("This object indicates per-hour weakest RSRQ value history. It contains a per-hour history of weakest RSRQ values for the last 72 hours. The octet in the string is the weakest RSRQ value measured in an hour interval.")
_CwceLteProfile_ObjectIdentity = ObjectIdentity
cwceLteProfile = _CwceLteProfile_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 2)
)
_CwceLteIpv4AddrType_Type = InetAddressType
_CwceLteIpv4AddrType_Object = MibScalar
cwceLteIpv4AddrType = _CwceLteIpv4AddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 2, 1),
    _CwceLteIpv4AddrType_Type()
)
cwceLteIpv4AddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwceLteIpv4AddrType.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteIpv4AddrType.setDescription("The object indicates the type of Internet address for IPv4 addresses used by profiles and PDNs. The valid value for this object is ipv4(1).")
_CwceLteIpv6AddrType_Type = InetAddressType
_CwceLteIpv6AddrType_Object = MibScalar
cwceLteIpv6AddrType = _CwceLteIpv6AddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 2, 2),
    _CwceLteIpv6AddrType_Type()
)
cwceLteIpv6AddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwceLteIpv6AddrType.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteIpv6AddrType.setDescription("The object indicates the type of Internet address for IPv6 addresses used by profiles and PDNs. The valid value for this object is ipv6(2).")
_CwceLteProfileTable_Object = MibTable
cwceLteProfileTable = _CwceLteProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 2, 3)
)
if mibBuilder.loadTexts:
    cwceLteProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteProfileTable.setDescription("This table contains Cellular LTE PDN profiles. Cellular device contains multiple profile entries which can be used to establish cellular data connections (PDN contexts). Users can choose any of available PDN profiles to establish data connections. Data connections are described in cwcePacketLteSessionTable. This table is valid only in 4G/LTE Technology mode.")
_CwceLteProfileEntry_Object = MibTableRow
cwceLteProfileEntry = _CwceLteProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 2, 3, 1)
)
cwceLteProfileEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-WAN-CELL-EXT-MIB", "cwceLteProfileIndex"),
)
if mibBuilder.loadTexts:
    cwceLteProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteProfileEntry.setDescription("An entry contains management information of Cellular 4G/LTE profile parameters. Entries in this table can be created or deleted using cwceLteProfileRowStatus object. An entry of this table is deleted by the agent if the corresponding entry in entPhysicalTable is removed.")


class _CwceLteProfileIndex_Type(Unsigned32):
    """Custom type cwceLteProfileIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CwceLteProfileIndex_Type.__name__ = "Unsigned32"
_CwceLteProfileIndex_Object = MibTableColumn
cwceLteProfileIndex = _CwceLteProfileIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 2, 3, 1, 1),
    _CwceLteProfileIndex_Type()
)
cwceLteProfileIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwceLteProfileIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteProfileIndex.setDescription("This object specifies profile index, combined with entPhysicalIndex to access profile table.")
_CwceLteProfileType_Type = CiscoWanCellExtProtocolType
_CwceLteProfileType_Object = MibTableColumn
cwceLteProfileType = _CwceLteProfileType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 2, 3, 1, 2),
    _CwceLteProfileType_Type()
)
cwceLteProfileType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwceLteProfileType.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteProfileType.setDescription("This object specifies the configured EPS Bearer type.")
_CwceLteProfileIPv4Addr_Type = InetAddress
_CwceLteProfileIPv4Addr_Object = MibTableColumn
cwceLteProfileIPv4Addr = _CwceLteProfileIPv4Addr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 2, 3, 1, 3),
    _CwceLteProfileIPv4Addr_Type()
)
cwceLteProfileIPv4Addr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwceLteProfileIPv4Addr.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteProfileIPv4Addr.setDescription("This object specifies the configured EPS Bearer IPv4 address. The type of this address is determined by the value of the cwceLteIpv4AddrType object. This object is valid only if the corresponding instance value of cwceLteProfileType is either 'ipv4' or 'ipv4V6'.")
_CwceLteProfileIPv6Addr_Type = InetAddress
_CwceLteProfileIPv6Addr_Object = MibTableColumn
cwceLteProfileIPv6Addr = _CwceLteProfileIPv6Addr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 2, 3, 1, 4),
    _CwceLteProfileIPv6Addr_Type()
)
cwceLteProfileIPv6Addr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwceLteProfileIPv6Addr.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteProfileIPv6Addr.setDescription("This object specifies the configured EPS Bearer IPv6 address. The type of this address is determined by the value of the cwceLteIpv6AddrType object. This object is valid only if the corresponding instance value of cwceLteProfileType is either 'ipv6' or 'ipv4V6'.")


class _CwceLteProfileApn_Type(SnmpAdminString):
    """Custom type cwceLteProfileApn based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CwceLteProfileApn_Type.__name__ = "SnmpAdminString"
_CwceLteProfileApn_Object = MibTableColumn
cwceLteProfileApn = _CwceLteProfileApn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 2, 3, 1, 5),
    _CwceLteProfileApn_Type()
)
cwceLteProfileApn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwceLteProfileApn.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteProfileApn.setDescription("This object specifies configured profile of Access Point Name (APN). The value of this object should be provided by the APN service provider.")
_CwceLteProfileApnAmbr_Type = Unsigned32
_CwceLteProfileApnAmbr_Object = MibTableColumn
cwceLteProfileApnAmbr = _CwceLteProfileApnAmbr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 2, 3, 1, 6),
    _CwceLteProfileApnAmbr_Type()
)
cwceLteProfileApnAmbr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwceLteProfileApnAmbr.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteProfileApnAmbr.setDescription("This object specifies the profile APN-AMBR. APN-AMBR is aggregate bit rate across all Non-GBR bearers and across all PDN connections of the same APN. The value APN-AMBR is a parameter which is defined as part of a user's subscription, but may be overridden by the PCRF.")
_CwceLteProfileStorage_Type = StorageType
_CwceLteProfileStorage_Object = MibTableColumn
cwceLteProfileStorage = _CwceLteProfileStorage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 2, 3, 1, 7),
    _CwceLteProfileStorage_Type()
)
cwceLteProfileStorage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwceLteProfileStorage.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteProfileStorage.setDescription("This object specifies the storage type for this conceptual row.")
_CwceLteProfileRowStatus_Type = RowStatus
_CwceLteProfileRowStatus_Object = MibTableColumn
cwceLteProfileRowStatus = _CwceLteProfileRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 2, 3, 1, 8),
    _CwceLteProfileRowStatus_Type()
)
cwceLteProfileRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwceLteProfileRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteProfileRowStatus.setDescription("This object specifies the status of the conceptual row. It's used to manage creation, modification and deletion of rows in this table. When a row is active, user cannot modify the value of the objects in that row. All objects in this row need to have valid value before the row can be active.")
_CwceLtePdnTable_Object = MibTable
cwceLtePdnTable = _CwceLtePdnTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 2, 4)
)
if mibBuilder.loadTexts:
    cwceLtePdnTable.setStatus("current")
if mibBuilder.loadTexts:
    cwceLtePdnTable.setDescription("This table contains Cellular 4G/LTE Packet Data Network(PDN) information of all the PDN capable interfaces in the system.")
_CwceLtePdnEntry_Object = MibTableRow
cwceLtePdnEntry = _CwceLtePdnEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 2, 4, 1)
)
cwceLtePdnEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cwceLtePdnEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwceLtePdnEntry.setDescription("An entry contains management information of Cellular 4G/LTE PDN parameters. An entry of this table is created if an interface capable of providing operational Cellular 4G/LTE PDN parameters is detected by the agent. An entry of this table is deleted by the agent if the corresponding entry in ifTable is removed.")
_CwceLtePdnProfileUsed_Type = Unsigned32
_CwceLtePdnProfileUsed_Object = MibTableColumn
cwceLtePdnProfileUsed = _CwceLtePdnProfileUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 2, 4, 1, 2),
    _CwceLtePdnProfileUsed_Type()
)
cwceLtePdnProfileUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwceLtePdnProfileUsed.setStatus("current")
if mibBuilder.loadTexts:
    cwceLtePdnProfileUsed.setDescription("This object indicates the cwceLteProfileIndex of the profile used by current EPS bearer to establish data connection.")


class _CwceLtePdnConnStatus_Type(Integer32):
    """Custom type cwceLtePdnConnStatus based on Integer32"""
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
        *(("unknown", 1),
          ("active", 2),
          ("inactive", 3))
    )


_CwceLtePdnConnStatus_Type.__name__ = "Integer32"
_CwceLtePdnConnStatus_Object = MibTableColumn
cwceLtePdnConnStatus = _CwceLtePdnConnStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 2, 4, 1, 3),
    _CwceLtePdnConnStatus_Type()
)
cwceLtePdnConnStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwceLtePdnConnStatus.setStatus("current")
if mibBuilder.loadTexts:
    cwceLtePdnConnStatus.setDescription("This object indicates PDN session status of the profile. This is active when the call is established and PDN context has become active.")
_CwceLtePdnType_Type = CiscoWanCellExtProtocolType
_CwceLtePdnType_Object = MibTableColumn
cwceLtePdnType = _CwceLtePdnType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 2, 4, 1, 4),
    _CwceLtePdnType_Type()
)
cwceLtePdnType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwceLtePdnType.setStatus("current")
if mibBuilder.loadTexts:
    cwceLtePdnType.setDescription("This object indicates current session PDN type.")
_CwceLtePdnIpv4Addr_Type = InetAddress
_CwceLtePdnIpv4Addr_Object = MibTableColumn
cwceLtePdnIpv4Addr = _CwceLtePdnIpv4Addr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 2, 4, 1, 5),
    _CwceLtePdnIpv4Addr_Type()
)
cwceLtePdnIpv4Addr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwceLtePdnIpv4Addr.setStatus("current")
if mibBuilder.loadTexts:
    cwceLtePdnIpv4Addr.setDescription("This object indicates current session EPS Bearer IPv4 address. The type of this address is determined by the value of the cwceLteIpv4AddrType object.")
_CwceLtePdnIpv6Addr_Type = InetAddress
_CwceLtePdnIpv6Addr_Object = MibTableColumn
cwceLtePdnIpv6Addr = _CwceLtePdnIpv6Addr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 2, 4, 1, 6),
    _CwceLtePdnIpv6Addr_Type()
)
cwceLtePdnIpv6Addr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwceLtePdnIpv6Addr.setStatus("current")
if mibBuilder.loadTexts:
    cwceLtePdnIpv6Addr.setDescription("This object indicates current session EPS Bearer IPv6 address. The type of this address is determined by the value of the cwceLteIpv6AddrType object.")
_CwceLtePdnPriDnsIpv4Addr_Type = InetAddress
_CwceLtePdnPriDnsIpv4Addr_Object = MibTableColumn
cwceLtePdnPriDnsIpv4Addr = _CwceLtePdnPriDnsIpv4Addr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 2, 4, 1, 7),
    _CwceLtePdnPriDnsIpv4Addr_Type()
)
cwceLtePdnPriDnsIpv4Addr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwceLtePdnPriDnsIpv4Addr.setStatus("current")
if mibBuilder.loadTexts:
    cwceLtePdnPriDnsIpv4Addr.setDescription("This object indicates current session EPS Bearer Primary DNS IPv4 address. The type of this address is determined by the value of the cwceLteIpv4AddrType object.")
_CwceLtePdnSecDnsIpv4Addr_Type = InetAddress
_CwceLtePdnSecDnsIpv4Addr_Object = MibTableColumn
cwceLtePdnSecDnsIpv4Addr = _CwceLtePdnSecDnsIpv4Addr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 2, 4, 1, 8),
    _CwceLtePdnSecDnsIpv4Addr_Type()
)
cwceLtePdnSecDnsIpv4Addr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwceLtePdnSecDnsIpv4Addr.setStatus("current")
if mibBuilder.loadTexts:
    cwceLtePdnSecDnsIpv4Addr.setDescription("This object indicates current session EPS Bearer Secondary DNS IPv4 address. The type of this address is determined by the value of the cwceLteIpv4AddrType object.")
_CwceLtePdnPriDnsIpv6Addr_Type = InetAddress
_CwceLtePdnPriDnsIpv6Addr_Object = MibTableColumn
cwceLtePdnPriDnsIpv6Addr = _CwceLtePdnPriDnsIpv6Addr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 2, 4, 1, 9),
    _CwceLtePdnPriDnsIpv6Addr_Type()
)
cwceLtePdnPriDnsIpv6Addr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwceLtePdnPriDnsIpv6Addr.setStatus("current")
if mibBuilder.loadTexts:
    cwceLtePdnPriDnsIpv6Addr.setDescription("This object indicates current session EPS Bearer Primary DNS IPv6 address. The type of this address is determined by the value of the cwceLteIpv6AddrType object.")
_CwceLtePdnSecDnsIpv6Addr_Type = InetAddress
_CwceLtePdnSecDnsIpv6Addr_Object = MibTableColumn
cwceLtePdnSecDnsIpv6Addr = _CwceLtePdnSecDnsIpv6Addr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 2, 4, 1, 10),
    _CwceLtePdnSecDnsIpv6Addr_Type()
)
cwceLtePdnSecDnsIpv6Addr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwceLtePdnSecDnsIpv6Addr.setStatus("current")
if mibBuilder.loadTexts:
    cwceLtePdnSecDnsIpv6Addr.setDescription("This object indicates current session EPS Bearer Secondary DNS IPv6 address. The type of this address is determined by the value of the cwceLteIpv6AddrType object.")
_CwceLteEpsBearerQosTable_Object = MibTable
cwceLteEpsBearerQosTable = _CwceLteEpsBearerQosTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 2, 5)
)
if mibBuilder.loadTexts:
    cwceLteEpsBearerQosTable.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteEpsBearerQosTable.setDescription("This table contains 4G/LTE QoS parameters requested by modem to the cellular network via PDN Context Activation Request message.")
_CwceLteEpsBearerQosEntry_Object = MibTableRow
cwceLteEpsBearerQosEntry = _CwceLteEpsBearerQosEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 2, 5, 1)
)
cwceLteEpsBearerQosEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WAN-CELL-EXT-MIB", "cwceLteEpsBearerId"),
)
if mibBuilder.loadTexts:
    cwceLteEpsBearerQosEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteEpsBearerQosEntry.setDescription("An entry contains management information of Cellular 4G/LTE QoS parameters. An entry of this table is created if an interface capable of providing operational Cellular 4G/LTE QoS parameters is detected by the agent. An entry of this table is deleted by the agent if the corresponding entry in ifTable is removed.")


class _CwceLteEpsBearerId_Type(Unsigned32):
    """Custom type cwceLteEpsBearerId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CwceLteEpsBearerId_Type.__name__ = "Unsigned32"
_CwceLteEpsBearerId_Object = MibTableColumn
cwceLteEpsBearerId = _CwceLteEpsBearerId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 2, 5, 1, 1),
    _CwceLteEpsBearerId_Type()
)
cwceLteEpsBearerId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwceLteEpsBearerId.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteEpsBearerId.setDescription("This object indicates the EPS Bearer Identity which is allocated by the Mobility Management Entity (MME).")


class _CwceLteEpsBearerType_Type(Integer32):
    """Custom type cwceLteEpsBearerType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("gbr", 1),
          ("nonGbr", 2),
          ("unknown", 3))
    )


_CwceLteEpsBearerType_Type.__name__ = "Integer32"
_CwceLteEpsBearerType_Object = MibTableColumn
cwceLteEpsBearerType = _CwceLteEpsBearerType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 2, 5, 1, 2),
    _CwceLteEpsBearerType_Type()
)
cwceLteEpsBearerType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwceLteEpsBearerType.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteEpsBearerType.setDescription("This object indicates the type of bearers. gbr - Guaranteed Bit Rate(GBR). GBR bearer has a minimum amount of bandwidth that is reserved by the network, and these resources are always consumed in a radio base station regardless of whether it is used or not. nonGbr - non-Guaranteed Bit Rate(Non-GBR). Non-GBR bearers are for best-effort services and do not consume any network resources. unknown - the type of bearers is unknown.")
_CwceLteEpsQCI_Type = Unsigned32
_CwceLteEpsQCI_Object = MibTableColumn
cwceLteEpsQCI = _CwceLteEpsQCI_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 2, 5, 1, 3),
    _CwceLteEpsQCI_Type()
)
cwceLteEpsQCI.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwceLteEpsQCI.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteEpsQCI.setDescription("This object indicates the QoS Class Identifier(QCI). The QCI along with the ARP characterizes the QoS of the bearer.")
_CwceLteEpsArp_Type = Unsigned32
_CwceLteEpsArp_Object = MibTableColumn
cwceLteEpsArp = _CwceLteEpsArp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 2, 5, 1, 4),
    _CwceLteEpsArp_Type()
)
cwceLteEpsArp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwceLteEpsArp.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteEpsArp.setDescription("This object indicates the Allocation and Retention Priority(ARP). ARP is a QoS parameter designed to facilitate decisions as to whether a bearer establishment/modification request can be accepted.")


class _CwceLteEpsBearerResType_Type(Integer32):
    """Custom type cwceLteEpsBearerResType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("defaultBearer", 1),
          ("dedicatedBearer", 2),
          ("unknown", 3))
    )


_CwceLteEpsBearerResType_Type.__name__ = "Integer32"
_CwceLteEpsBearerResType_Object = MibTableColumn
cwceLteEpsBearerResType = _CwceLteEpsBearerResType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 2, 5, 1, 5),
    _CwceLteEpsBearerResType_Type()
)
cwceLteEpsBearerResType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwceLteEpsBearerResType.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteEpsBearerResType.setDescription("This object indicates the Bearer resource type.")
_CwceLteEpsGbr_Type = Unsigned32
_CwceLteEpsGbr_Object = MibTableColumn
cwceLteEpsGbr = _CwceLteEpsGbr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 2, 5, 1, 6),
    _CwceLteEpsGbr_Type()
)
cwceLteEpsGbr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwceLteEpsGbr.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteEpsGbr.setDescription("This object indicates the Guaranteed Bit Rate(GBR) which determines the resource reservation to guarantee a given data rate.")
_CwceLteEpsMbr_Type = Unsigned32
_CwceLteEpsMbr_Object = MibTableColumn
cwceLteEpsMbr = _CwceLteEpsMbr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 2, 5, 1, 7),
    _CwceLteEpsMbr_Type()
)
cwceLteEpsMbr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwceLteEpsMbr.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteEpsMbr.setDescription("This object indicates the Maximum Bit Rate(MBR) which is used for policing the user traffic.")
_CwceLteEpsAmbr_Type = Unsigned32
_CwceLteEpsAmbr_Object = MibTableColumn
cwceLteEpsAmbr = _CwceLteEpsAmbr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 2, 5, 1, 8),
    _CwceLteEpsAmbr_Type()
)
cwceLteEpsAmbr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwceLteEpsAmbr.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteEpsAmbr.setDescription("This object indicates the Aggregated Maximum Bit Rate. This object is valid only if the value of the corresponding cwceLteEpsBearerResType is 'defaultBearer'.")
_CwceLteEpsTotalBytesTx_Type = Counter64
_CwceLteEpsTotalBytesTx_Object = MibTableColumn
cwceLteEpsTotalBytesTx = _CwceLteEpsTotalBytesTx_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 2, 5, 1, 9),
    _CwceLteEpsTotalBytesTx_Type()
)
cwceLteEpsTotalBytesTx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwceLteEpsTotalBytesTx.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteEpsTotalBytesTx.setUnits("bytes")
if mibBuilder.loadTexts:
    cwceLteEpsTotalBytesTx.setDescription("This object indicates the total data bytes transmitted by this bearer.")
_CwceLteEpsTotalBytesRx_Type = Counter64
_CwceLteEpsTotalBytesRx_Object = MibTableColumn
cwceLteEpsTotalBytesRx = _CwceLteEpsTotalBytesRx_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 2, 5, 1, 10),
    _CwceLteEpsTotalBytesRx_Type()
)
cwceLteEpsTotalBytesRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwceLteEpsTotalBytesRx.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteEpsTotalBytesRx.setUnits("bytes")
if mibBuilder.loadTexts:
    cwceLteEpsTotalBytesRx.setDescription("This object indicates the total data bytes received by this bearer.")
_CwceLteEpsPacketsTx_Type = Counter64
_CwceLteEpsPacketsTx_Object = MibTableColumn
cwceLteEpsPacketsTx = _CwceLteEpsPacketsTx_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 2, 5, 1, 11),
    _CwceLteEpsPacketsTx_Type()
)
cwceLteEpsPacketsTx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwceLteEpsPacketsTx.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteEpsPacketsTx.setUnits("packets")
if mibBuilder.loadTexts:
    cwceLteEpsPacketsTx.setDescription("This object indicates the number of packets transmitted by this bearer.")
_CwceLteEpsPacketsRx_Type = Counter64
_CwceLteEpsPacketsRx_Object = MibTableColumn
cwceLteEpsPacketsRx = _CwceLteEpsPacketsRx_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 1, 1, 2, 5, 1, 12),
    _CwceLteEpsPacketsRx_Type()
)
cwceLteEpsPacketsRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwceLteEpsPacketsRx.setStatus("current")
if mibBuilder.loadTexts:
    cwceLteEpsPacketsRx.setUnits("packets")
if mibBuilder.loadTexts:
    cwceLteEpsPacketsRx.setDescription("This object indicates the number of packets received by this bearer.")
_CiscoWanCellExtMIBConform_ObjectIdentity = ObjectIdentity
ciscoWanCellExtMIBConform = _CiscoWanCellExtMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 2)
)
_CiscoWanCellExtMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoWanCellExtMIBCompliances = _CiscoWanCellExtMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 2, 1)
)
_CiscoWanCellExtMIBGroups_ObjectIdentity = ObjectIdentity
ciscoWanCellExtMIBGroups = _CiscoWanCellExtMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 2, 2)
)

# Managed Objects groups

ciscoWanCellExtMIBLteObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 2, 2, 1)
)
ciscoWanCellExtMIBLteObjectGroup.setObjects(
      *(("CISCO-WAN-CELL-EXT-MIB", "cwceLteCurrRsrp"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteCurrRsrq"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteCurrSnr"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteCurrSinr"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteCurrCqiIndex"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteNotifRsrp"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteNotifRsrq"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteRsrpOnsetNotifThreshold"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteRsrpAbateNotifThreshold"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteRsrqOnsetNotifThreshold"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteRsrqAbateNotifThreshold"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteRsrpOnsetNotifFlag"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteRsrpAbateNotifFlag"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteRsrqOnsetNotifFlag"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteRsrqAbateNotifFlag"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteCurrOperatingBand"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteRadioHistoryRsrpPerSecond"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteRadioHistoryRsrpPerMinute"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteRadioHistoryRsrpPerHour"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteRadioHistoryRsrqPerSecond"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteRadioHistoryRsrqPerMinute"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteRadioHistoryRsrqPerHour"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteIpv4AddrType"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteIpv6AddrType"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteProfileType"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteProfileIPv4Addr"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteProfileIPv6Addr"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteProfileApn"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteProfileApnAmbr"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteProfileStorage"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteProfileRowStatus"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLtePdnProfileUsed"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLtePdnConnStatus"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLtePdnType"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLtePdnIpv4Addr"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLtePdnIpv6Addr"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLtePdnPriDnsIpv4Addr"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLtePdnSecDnsIpv4Addr"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLtePdnPriDnsIpv6Addr"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLtePdnSecDnsIpv6Addr"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteEpsBearerType"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteEpsArp"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteEpsQCI"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteEpsBearerResType"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteEpsGbr"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteEpsMbr"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteEpsAmbr"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteEpsTotalBytesTx"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteEpsTotalBytesRx"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteEpsPacketsTx"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteEpsPacketsRx"))
)
if mibBuilder.loadTexts:
    ciscoWanCellExtMIBLteObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWanCellExtMIBLteObjectGroup.setDescription("A collection of objects for Cellular 4G/LTE.")


# Notification objects

cwceLteRsrqOnsetNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 0, 1)
)
cwceLteRsrqOnsetNotif.setObjects(
      *(("ENTITY-MIB", "entPhysicalName"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteRsrqOnsetNotifFlag"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteNotifRsrq"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteRsrqOnsetNotifThreshold"))
)
if mibBuilder.loadTexts:
    cwceLteRsrqOnsetNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwceLteRsrqOnsetNotif.setDescription("If RSRQ goes below cwceLteRsrqOnsetNotifThreshold and the service bit in cwceLteRsrqOnsetNotifFlag is set, this notification will be generated. Object cwceLteRsrqOnsetNotifFlag will indicate which service generates this notification and the associated RSRQ will be reported in cwceLteNotifRsrq. Please note that cwceLteNotifRsrq is used to indicate the RSRQ value that triggers the notification, user should go to the corresponding radio table to get the current RSRQ value.")

cwceLteRsrqAbateNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 0, 2)
)
cwceLteRsrqAbateNotif.setObjects(
      *(("ENTITY-MIB", "entPhysicalName"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteRsrqAbateNotifFlag"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteNotifRsrq"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteRsrqAbateNotifThreshold"))
)
if mibBuilder.loadTexts:
    cwceLteRsrqAbateNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwceLteRsrqAbateNotif.setDescription("If RSRQ goes above cwceLteRsrqAbateNotifThreshold and the service bit in cwceLteRsrqOnsetNotifFlag is set, this notification will be generated. Object cwceLteRsrqAbateNotifFlag will indicate which service generates this notification and the associated RSRQ will be reported in cwceLteNotifRsrq. Please note that cwceLteNotifRsrq is used to indicate the RSRQ value that triggers the notification, user should go to the corresponding radio table to get the current RSRQ value.")

cwceLteRsrpOnsetNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 0, 3)
)
cwceLteRsrpOnsetNotif.setObjects(
      *(("ENTITY-MIB", "entPhysicalName"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteRsrpOnsetNotifFlag"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteNotifRsrp"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteRsrpOnsetNotifThreshold"))
)
if mibBuilder.loadTexts:
    cwceLteRsrpOnsetNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwceLteRsrpOnsetNotif.setDescription("If RSRP goes below cwceLteRsrpOnsetNotifThreshold and the service bit in cwceLteRsrpOnsetNotifFlag is set, this notification will be generated. Object cwceLteRsrpOnsetNotifFlag will indicate which service generates this notification and the associated RSRP will be reported in cwceLteNotifRsrp. Please note that cwceLteNotifRsrp is used to indicate the RSRP value that triggers the notification, user should go to the corresponding radio table to get the current RSRP value.")

cwceLteRsrpAbateNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 0, 4)
)
cwceLteRsrpAbateNotif.setObjects(
      *(("ENTITY-MIB", "entPhysicalName"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteRsrpAbateNotifFlag"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteNotifRsrp"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteRsrpAbateNotifThreshold"))
)
if mibBuilder.loadTexts:
    cwceLteRsrpAbateNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwceLteRsrpAbateNotif.setDescription("If RSRP goes above cwceLteRsrqAbateNotifThreshold and the service bit in cwceLteRsrpOnsetNotifFlag is set, this notification will be generated. Object cwceLteRsrpAbateNotifFlag will indicate which service generates this notification and the associated RSRP will be reported in cwceLteNotifRsrp. Please note that cwceLteNotifRsrp is used to indicate the RSRP value that triggers the notification, user should go to the corresponding radio table to get the current RSRP value.")


# Notifications groups

ciscoWanCellExtMIBNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 2, 2, 2)
)
ciscoWanCellExtMIBNotificationGroup.setObjects(
      *(("CISCO-WAN-CELL-EXT-MIB", "cwceLteRsrqOnsetNotif"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteRsrqAbateNotif"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteRsrpOnsetNotif"),
        ("CISCO-WAN-CELL-EXT-MIB", "cwceLteRsrpAbateNotif"))
)
if mibBuilder.loadTexts:
    ciscoWanCellExtMIBNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoWanCellExtMIBNotificationGroup.setDescription("A collection of objects for Cellular WAN notifications.")


# Agent capabilities


# Module compliance

ciscoWanCellExtMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 817, 2, 1, 1)
)
ciscoWanCellExtMIBCompliance.setObjects(
      *(("CISCO-WAN-CELL-EXT-MIB", "ciscoWanCellExtMIBNotificationGroup"),
        ("CISCO-WAN-CELL-EXT-MIB", "ciscoWanCellExtMIBLteObjectGroup"))
)
if mibBuilder.loadTexts:
    ciscoWanCellExtMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoWanCellExtMIBCompliance.setDescription("The compliance statement for the CISCO-WAN-CELL-EXT-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WAN-CELL-EXT-MIB",
    **{"CiscoWanCellExtProtocolType": CiscoWanCellExtProtocolType,
       "CiscoWanCellExtRsrp": CiscoWanCellExtRsrp,
       "CiscoWanCellExtRsrq": CiscoWanCellExtRsrq,
       "CiscoWanCellExtCqiIndex": CiscoWanCellExtCqiIndex,
       "CiscoWanCellExtSNR": CiscoWanCellExtSNR,
       "CiscoWanCellExtSINR": CiscoWanCellExtSINR,
       "ciscoWanCellExtMIB": ciscoWanCellExtMIB,
       "ciscoWanCellExtMIBNotifs": ciscoWanCellExtMIBNotifs,
       "cwceLteRsrqOnsetNotif": cwceLteRsrqOnsetNotif,
       "cwceLteRsrqAbateNotif": cwceLteRsrqAbateNotif,
       "cwceLteRsrpOnsetNotif": cwceLteRsrpOnsetNotif,
       "cwceLteRsrpAbateNotif": cwceLteRsrpAbateNotif,
       "ciscoWanCellExtMIBObjects": ciscoWanCellExtMIBObjects,
       "ciscoWanCellExtLte": ciscoWanCellExtLte,
       "cwceLteRadio": cwceLteRadio,
       "cwceLteRadioTable": cwceLteRadioTable,
       "cwceLteRadioEntry": cwceLteRadioEntry,
       "cwceLteCurrRsrp": cwceLteCurrRsrp,
       "cwceLteCurrRsrq": cwceLteCurrRsrq,
       "cwceLteCurrSnr": cwceLteCurrSnr,
       "cwceLteCurrSinr": cwceLteCurrSinr,
       "cwceLteCurrCqiIndex": cwceLteCurrCqiIndex,
       "cwceLteCurrOperatingBand": cwceLteCurrOperatingBand,
       "cwceLteNotifRsrp": cwceLteNotifRsrp,
       "cwceLteNotifRsrq": cwceLteNotifRsrq,
       "cwceLteRsrpOnsetNotifThreshold": cwceLteRsrpOnsetNotifThreshold,
       "cwceLteRsrpAbateNotifThreshold": cwceLteRsrpAbateNotifThreshold,
       "cwceLteRsrqOnsetNotifThreshold": cwceLteRsrqOnsetNotifThreshold,
       "cwceLteRsrqAbateNotifThreshold": cwceLteRsrqAbateNotifThreshold,
       "cwceLteRsrpOnsetNotifFlag": cwceLteRsrpOnsetNotifFlag,
       "cwceLteRsrpAbateNotifFlag": cwceLteRsrpAbateNotifFlag,
       "cwceLteRsrqOnsetNotifFlag": cwceLteRsrqOnsetNotifFlag,
       "cwceLteRsrqAbateNotifFlag": cwceLteRsrqAbateNotifFlag,
       "cwceLteRadioHistory": cwceLteRadioHistory,
       "cwceLteRadioHistoryRsrpTable": cwceLteRadioHistoryRsrpTable,
       "cwceLteRadioHistoryRsrpEntry": cwceLteRadioHistoryRsrpEntry,
       "cwceLteRadioHistoryRsrpPerSecond": cwceLteRadioHistoryRsrpPerSecond,
       "cwceLteRadioHistoryRsrpPerMinute": cwceLteRadioHistoryRsrpPerMinute,
       "cwceLteRadioHistoryRsrpPerHour": cwceLteRadioHistoryRsrpPerHour,
       "cwceLteRadioHistoryRsrqTable": cwceLteRadioHistoryRsrqTable,
       "cwceLteRadioHistoryRsrqEntry": cwceLteRadioHistoryRsrqEntry,
       "cwceLteRadioHistoryRsrqPerSecond": cwceLteRadioHistoryRsrqPerSecond,
       "cwceLteRadioHistoryRsrqPerMinute": cwceLteRadioHistoryRsrqPerMinute,
       "cwceLteRadioHistoryRsrqPerHour": cwceLteRadioHistoryRsrqPerHour,
       "cwceLteProfile": cwceLteProfile,
       "cwceLteIpv4AddrType": cwceLteIpv4AddrType,
       "cwceLteIpv6AddrType": cwceLteIpv6AddrType,
       "cwceLteProfileTable": cwceLteProfileTable,
       "cwceLteProfileEntry": cwceLteProfileEntry,
       "cwceLteProfileIndex": cwceLteProfileIndex,
       "cwceLteProfileType": cwceLteProfileType,
       "cwceLteProfileIPv4Addr": cwceLteProfileIPv4Addr,
       "cwceLteProfileIPv6Addr": cwceLteProfileIPv6Addr,
       "cwceLteProfileApn": cwceLteProfileApn,
       "cwceLteProfileApnAmbr": cwceLteProfileApnAmbr,
       "cwceLteProfileStorage": cwceLteProfileStorage,
       "cwceLteProfileRowStatus": cwceLteProfileRowStatus,
       "cwceLtePdnTable": cwceLtePdnTable,
       "cwceLtePdnEntry": cwceLtePdnEntry,
       "cwceLtePdnProfileUsed": cwceLtePdnProfileUsed,
       "cwceLtePdnConnStatus": cwceLtePdnConnStatus,
       "cwceLtePdnType": cwceLtePdnType,
       "cwceLtePdnIpv4Addr": cwceLtePdnIpv4Addr,
       "cwceLtePdnIpv6Addr": cwceLtePdnIpv6Addr,
       "cwceLtePdnPriDnsIpv4Addr": cwceLtePdnPriDnsIpv4Addr,
       "cwceLtePdnSecDnsIpv4Addr": cwceLtePdnSecDnsIpv4Addr,
       "cwceLtePdnPriDnsIpv6Addr": cwceLtePdnPriDnsIpv6Addr,
       "cwceLtePdnSecDnsIpv6Addr": cwceLtePdnSecDnsIpv6Addr,
       "cwceLteEpsBearerQosTable": cwceLteEpsBearerQosTable,
       "cwceLteEpsBearerQosEntry": cwceLteEpsBearerQosEntry,
       "cwceLteEpsBearerId": cwceLteEpsBearerId,
       "cwceLteEpsBearerType": cwceLteEpsBearerType,
       "cwceLteEpsQCI": cwceLteEpsQCI,
       "cwceLteEpsArp": cwceLteEpsArp,
       "cwceLteEpsBearerResType": cwceLteEpsBearerResType,
       "cwceLteEpsGbr": cwceLteEpsGbr,
       "cwceLteEpsMbr": cwceLteEpsMbr,
       "cwceLteEpsAmbr": cwceLteEpsAmbr,
       "cwceLteEpsTotalBytesTx": cwceLteEpsTotalBytesTx,
       "cwceLteEpsTotalBytesRx": cwceLteEpsTotalBytesRx,
       "cwceLteEpsPacketsTx": cwceLteEpsPacketsTx,
       "cwceLteEpsPacketsRx": cwceLteEpsPacketsRx,
       "ciscoWanCellExtMIBConform": ciscoWanCellExtMIBConform,
       "ciscoWanCellExtMIBCompliances": ciscoWanCellExtMIBCompliances,
       "ciscoWanCellExtMIBCompliance": ciscoWanCellExtMIBCompliance,
       "ciscoWanCellExtMIBGroups": ciscoWanCellExtMIBGroups,
       "ciscoWanCellExtMIBLteObjectGroup": ciscoWanCellExtMIBLteObjectGroup,
       "ciscoWanCellExtMIBNotificationGroup": ciscoWanCellExtMIBNotificationGroup}
)
