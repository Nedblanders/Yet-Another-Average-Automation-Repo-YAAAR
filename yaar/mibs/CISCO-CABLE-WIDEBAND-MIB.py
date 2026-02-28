# SNMP MIB module (CISCO-CABLE-WIDEBAND-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CABLE-WIDEBAND-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:08:07 2026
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

(docsIfCmtsCmStatusIndex,) = mibBuilder.importSymbols(
    "DOCS-IF-MIB",
    "docsIfCmtsCmStatusIndex")

(PhysicalIndexOrZero,
 entPhysicalIndex,
 entPhysicalName) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "PhysicalIndexOrZero",
    "entPhysicalIndex",
    "entPhysicalName")

(InterfaceIndex,
 InterfaceIndexOrZero,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
    "InterfaceIndexOrZero",
    "ifIndex")

(InetAddress,
 InetAddressType,
 InetPortNumber) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType",
    "InetPortNumber")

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
 MacAddress,
 PhysAddress,
 RowStatus,
 StorageType,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoCableWidebandMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 479)
)
if mibBuilder.loadTexts:
    ciscoCableWidebandMIB.setRevisions(
        ("2011-01-05 00:00",
         "2010-07-15 00:00",
         "2008-12-03 00:00",
         "2006-06-06 00:00")
    )
if mibBuilder.loadTexts:
    ciscoCableWidebandMIB.setLastUpdated("201101050000Z")
if mibBuilder.loadTexts:
    ciscoCableWidebandMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCableWidebandMIB.setContactInfo("Cisco Systems Customer Service Postal: Cisco Systems 170 West Tasman Drive San Jose, CA 95134 U.S.A. Phone: +1 800 553-NETS E-mail: cs-ubr@cisco.com")
if mibBuilder.loadTexts:
    ciscoCableWidebandMIB.setDescription("This is the MIB module for the support of Channel Bonding Protocol for the Cable Modem Termination System (CMTS). Wideband DOCSIS is a method of increasing downstream bandwidth by simultaneously transmitting DOCSIS data over multiple RF channels. This DOCSIS data is organized as a sequence of 188-byte MPEG-TS data packets. A Wideband CMTS (WCMTS) is a CMTS that also transmits Wideband MPEG-TS packets. An Edge QAM (Quadrature Amplitude Modulation) device is one which provides the QAM and used to couple the Wideband MPEG-TS packet onto the HFC plant. A Wideband Cable Modem (WCM) is a CableModem (CM) that is able to receive Wideband MPEG-TS packets. A wideband channel or Bonded Group (BG) is a logical grouping of one or more physical RF channels over which MPEG-TS packets are carried. Wideband channel carries DOCSIS bonded packets encapsulated in MPEG-TS packets from a WCMTS to one or more WCMs. Packets outgoing from WCMTS to the WCM are formatted with the DOCSIS Header. The DOCSIS packets are then formatted into MPEG-TS data packets. These are 188 byte MPEG packets containing the DOCSIS information. Within DOCSIS Header of the WB Channel there is an extended header called, DOCSIS Bonding Extended Header, the format of which is shown below: -------------------------------------------------------- | ---------------------------------------------------- | | | TYPE | LEN | BSID | SEQ | | ---------------------------------------------------- | | | byte 0 | byte 1-2 | byte 3-4 | |--------------------------------------------------------| DOCSIS Bonding Extended Header BSID is the Bonding Service IDentifier, it defines a sequence number for a Wideband channel. It is used by the WCM to re-sequence packets received over downstream channels to maintain packet order. SEQ is per service flow sequence number. Whereas TYPE is the type of the Bonding Extended Header and LEN specifies its length. A Narrowband Channel is a standard DOCSIS downstream channel which contains exactly one RF channel. The wideband protocol utilizes the existing narrowband downstream channel for carrying the MAC management and signaling messages and the associated narrowband upstream for return data traffic and signaling. The channel bonding protocol supports multiple wideband bonded groups. This will allow the WCM to listen to multiple bonded groups at the same time. This would support (for example) multicast video being sent to a CPE device on the LAN side of the WCM in addition to standard DOCSIS data. Channel Bonding allows two types of Bonding Group (BG) interfaces. These are Secondary BG interface and non-Secondary BG interface. The Secondary BG interfaces will carry the multicast traffic, whereas, the non-Secondary BG interface will carry the non-multicast traffic. This MIB also allows for configuration of the RF channels on the WCMTS, as well as the association between the RF and narrowband downstream channels with the BG channel. Fiber Node is an optical node which terminates the fiber based downstream signal as an electrical signal onto a coaxial RF cable. DEPI: Downstream external physical interface. TSID: MPEG2 Transport Stream ID. SFP: Small Form-Factor Pluggable.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoCableWidebandMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoCableWidebandMIBNotifs = _CiscoCableWidebandMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 0)
)
_CiscoCableWidebandMIBObjects_ObjectIdentity = ObjectIdentity
ciscoCableWidebandMIBObjects = _CiscoCableWidebandMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1)
)
_CcwbRFChannelTable_Object = MibTable
ccwbRFChannelTable = _CcwbRFChannelTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 1)
)
if mibBuilder.loadTexts:
    ccwbRFChannelTable.setStatus("current")
if mibBuilder.loadTexts:
    ccwbRFChannelTable.setDescription("This table contains attributes of the physical RF channels. MPEG-TS packets are sent across RF channels within a wideband channel. These physical RF channels might be present on a different system but the WCMTS entity requires the knowledge of that system for its operation.")
_CcwbRFChannelEntry_Object = MibTableRow
ccwbRFChannelEntry = _CcwbRFChannelEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 1, 1)
)
ccwbRFChannelEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-CABLE-WIDEBAND-MIB", "ccwbRFChannelNum"),
)
if mibBuilder.loadTexts:
    ccwbRFChannelEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccwbRFChannelEntry.setDescription("An entry provides a list of attributes for a single downstream RF channel per WCMTS entity. An entry in this table exists for each configured RF channel on the WCMTS entity that provides the wideband DOCSIS functionality. The index, entPhysicalIndex, used here is the physical index of the wideband controller card. Since RF channels are considered part of the Wideband controller card, hence entPhysicalIndex is used for associating RF channels.")


class _CcwbRFChannelNum_Type(Unsigned32):
    """Custom type ccwbRFChannelNum based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CcwbRFChannelNum_Type.__name__ = "Unsigned32"
_CcwbRFChannelNum_Object = MibTableColumn
ccwbRFChannelNum = _CcwbRFChannelNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 1, 1, 1),
    _CcwbRFChannelNum_Type()
)
ccwbRFChannelNum.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccwbRFChannelNum.setStatus("current")
if mibBuilder.loadTexts:
    ccwbRFChannelNum.setDescription("The WCMTS identification of the RF channel. The range of this object is limited to 0-18 in the case of annex A/256qam, and 0-23 for Annex B and C.")


class _CcwbRFChannelFrequency_Type(Unsigned32):
    """Custom type ccwbRFChannelFrequency based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000000000),
    )


_CcwbRFChannelFrequency_Type.__name__ = "Unsigned32"
_CcwbRFChannelFrequency_Object = MibTableColumn
ccwbRFChannelFrequency = _CcwbRFChannelFrequency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 1, 1, 2),
    _CcwbRFChannelFrequency_Type()
)
ccwbRFChannelFrequency.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccwbRFChannelFrequency.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccwbRFChannelFrequency.setUnits("hertz")
if mibBuilder.loadTexts:
    ccwbRFChannelFrequency.setReference("DOCSIS-RFI-SPEC: SP-RFIv1.1-I05-000714, Tables 4-1, 6-14.")
if mibBuilder.loadTexts:
    ccwbRFChannelFrequency.setDescription("The center of the downstream frequency associated with this RF channel. The final downstream RF frequency may be provided by an edge QAM device or the CMTS itself. See the associated compliance object for a description of valid frequencies that may be written to this object. If the downstream frequency associated with this RF channel is greater than the maximum value reportable by this object then this object should report its maximum value (1,000,000,000) and ccwbRFChannelFrequencyRev1 must be used to report the downstream frequency. This object is deprecated and replaced by ccwbRFChannelFrequencyRev1.")


class _CcwbRFChannelWidth_Type(Unsigned32):
    """Custom type ccwbRFChannelWidth based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16000000),
    )


_CcwbRFChannelWidth_Type.__name__ = "Unsigned32"
_CcwbRFChannelWidth_Object = MibTableColumn
ccwbRFChannelWidth = _CcwbRFChannelWidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 1, 1, 3),
    _CcwbRFChannelWidth_Type()
)
ccwbRFChannelWidth.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccwbRFChannelWidth.setStatus("current")
if mibBuilder.loadTexts:
    ccwbRFChannelWidth.setUnits("hertz")
if mibBuilder.loadTexts:
    ccwbRFChannelWidth.setReference("DOCSIS-RFI-SPEC: SP-RFIv1.1-I05-000714, Table 6-14.")
if mibBuilder.loadTexts:
    ccwbRFChannelWidth.setDescription("The bandwidth of this downstream RF channel. Most implementations are expected to support a channel width of 6 MHz (North America) and/or 8 MHz (Europe). See the associated compliance object for a description of the valid channel widths for this object.")


class _CcwbRFChannelModulation_Type(Integer32):
    """Custom type ccwbRFChannelModulation based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("qam64", 1),
          ("qam256", 2),
          ("qam1024", 3))
    )


_CcwbRFChannelModulation_Type.__name__ = "Integer32"
_CcwbRFChannelModulation_Object = MibTableColumn
ccwbRFChannelModulation = _CcwbRFChannelModulation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 1, 1, 4),
    _CcwbRFChannelModulation_Type()
)
ccwbRFChannelModulation.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccwbRFChannelModulation.setStatus("current")
if mibBuilder.loadTexts:
    ccwbRFChannelModulation.setReference("DOCSIS-RFI-SPEC: SP-RFIv1.1-I05-000714, Table 6-14.")
if mibBuilder.loadTexts:
    ccwbRFChannelModulation.setDescription("The modulation type associated with this downstream RF channel. See the associated conformance object for write conditions an limitations. See the DOCSIS specification for specifics on the modulation profiles implied by qam64 qam256 and qam1024. qam64, qam256 and qam1024 are various modulation schemes often used in digital cable and cable modem applications. The numbers 64/256/1024 in qam represent constellation points, which is the measurement of qam transmission capability, the higher the number, higher the bits that can be transmitted.")


class _CcwbRFChannelAnnex_Type(Integer32):
    """Custom type ccwbRFChannelAnnex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("annexA", 1),
          ("annexB", 2),
          ("annexC", 3))
    )


_CcwbRFChannelAnnex_Type.__name__ = "Integer32"
_CcwbRFChannelAnnex_Object = MibTableColumn
ccwbRFChannelAnnex = _CcwbRFChannelAnnex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 1, 1, 5),
    _CcwbRFChannelAnnex_Type()
)
ccwbRFChannelAnnex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccwbRFChannelAnnex.setStatus("current")
if mibBuilder.loadTexts:
    ccwbRFChannelAnnex.setReference("DOCSIS-RFI-SPEC: SP-RFIv1.1-I05-000714, Section 2.2.")
if mibBuilder.loadTexts:
    ccwbRFChannelAnnex.setDescription("The value of this object indicates the conformance of the implementation to important regional cable standards. annexA : Annex A from ITU-J83 is used. annexB : Annex B from ITU-J83 is used. annexC : Annex C from ITU-J83 is used.")
_CcwbRFChannelMpegPkts_Type = Counter64
_CcwbRFChannelMpegPkts_Object = MibTableColumn
ccwbRFChannelMpegPkts = _CcwbRFChannelMpegPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 1, 1, 6),
    _CcwbRFChannelMpegPkts_Type()
)
ccwbRFChannelMpegPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccwbRFChannelMpegPkts.setStatus("current")
if mibBuilder.loadTexts:
    ccwbRFChannelMpegPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    ccwbRFChannelMpegPkts.setDescription("The number of MPEG packets transmitted on this RF channel.")


class _CcwbRFChannelStorageType_Type(StorageType):
    """Custom type ccwbRFChannelStorageType based on StorageType"""
    defaultValue = 2


_CcwbRFChannelStorageType_Type.__name__ = "StorageType"
_CcwbRFChannelStorageType_Object = MibTableColumn
ccwbRFChannelStorageType = _CcwbRFChannelStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 1, 1, 7),
    _CcwbRFChannelStorageType_Type()
)
ccwbRFChannelStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccwbRFChannelStorageType.setStatus("current")
if mibBuilder.loadTexts:
    ccwbRFChannelStorageType.setDescription("The storage type for this conceptual row.")
_CcwbRFChannelRowStatus_Type = RowStatus
_CcwbRFChannelRowStatus_Object = MibTableColumn
ccwbRFChannelRowStatus = _CcwbRFChannelRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 1, 1, 8),
    _CcwbRFChannelRowStatus_Type()
)
ccwbRFChannelRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccwbRFChannelRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccwbRFChannelRowStatus.setDescription("Controls and reflects the status of rows in this table. It can be used for creating and deleting entries in this table. The ccwbRFChannelAnnex and ccwbRFChannelModulation must be valid for a row to be created.")


class _CcwbRFChannelUtilization_Type(Unsigned32):
    """Custom type ccwbRFChannelUtilization based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CcwbRFChannelUtilization_Type.__name__ = "Unsigned32"
_CcwbRFChannelUtilization_Object = MibTableColumn
ccwbRFChannelUtilization = _CcwbRFChannelUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 1, 1, 9),
    _CcwbRFChannelUtilization_Type()
)
ccwbRFChannelUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccwbRFChannelUtilization.setStatus("current")
if mibBuilder.loadTexts:
    ccwbRFChannelUtilization.setUnits("percent")
if mibBuilder.loadTexts:
    ccwbRFChannelUtilization.setDescription("The calculated and truncated utilization for this RF channel over the previous complete measuring interval. The configured duration of the measurement intervals is defined in the ccwbRFChanUtilInterval object. The utilization index is a percentage expressing the ratio between bytes used to transmit data versus the total number of bytes transmitted in the raw bandwidth of the RF channel.")


class _CcwbRFChannelFrequencyRev1_Type(Unsigned32):
    """Custom type ccwbRFChannelFrequencyRev1 based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(55000000, 1050000000),
    )


_CcwbRFChannelFrequencyRev1_Type.__name__ = "Unsigned32"
_CcwbRFChannelFrequencyRev1_Object = MibTableColumn
ccwbRFChannelFrequencyRev1 = _CcwbRFChannelFrequencyRev1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 1, 1, 10),
    _CcwbRFChannelFrequencyRev1_Type()
)
ccwbRFChannelFrequencyRev1.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccwbRFChannelFrequencyRev1.setStatus("current")
if mibBuilder.loadTexts:
    ccwbRFChannelFrequencyRev1.setUnits("hertz")
if mibBuilder.loadTexts:
    ccwbRFChannelFrequencyRev1.setReference("DOCSIS-RFI-SPEC: SP-RFIv1.1-I05-000714, Tables 4-1, 6-14.")
if mibBuilder.loadTexts:
    ccwbRFChannelFrequencyRev1.setDescription("The center of the downstream frequency associated with this RF channel. The final downstream RF frequency may be provided by an edge QAM device or the CMTS itself. See the associated compliance object for a description of valid frequencies that may be written to this object.")
_CcwbRFChannelQamTable_Object = MibTable
ccwbRFChannelQamTable = _CcwbRFChannelQamTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 2)
)
if mibBuilder.loadTexts:
    ccwbRFChannelQamTable.setStatus("current")
if mibBuilder.loadTexts:
    ccwbRFChannelQamTable.setDescription("This table contains information of the external edge QAM which provide the physical RF channels which are available to the wideband channels.")
_CcwbRFChannelQamEntry_Object = MibTableRow
ccwbRFChannelQamEntry = _CcwbRFChannelQamEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 2, 1)
)
if mibBuilder.loadTexts:
    ccwbRFChannelQamEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccwbRFChannelQamEntry.setDescription("An entry provides a list of attributes for a single RF channel which can be physically present on an external edge QAM device. An entry in this table exists for each configured RF channel on the WCMTS module that provides the wideband DOCSIS functionality.")


class _CcwbRFChanQamIPAddressType_Type(InetAddressType):
    """Custom type ccwbRFChanQamIPAddressType based on InetAddressType"""
    defaultValue = 1


_CcwbRFChanQamIPAddressType_Type.__name__ = "InetAddressType"
_CcwbRFChanQamIPAddressType_Object = MibTableColumn
ccwbRFChanQamIPAddressType = _CcwbRFChanQamIPAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 2, 1, 1),
    _CcwbRFChanQamIPAddressType_Type()
)
ccwbRFChanQamIPAddressType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccwbRFChanQamIPAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ccwbRFChanQamIPAddressType.setDescription("The type of internet address. This object identifies the internet address type specified by ccwbRFChanQamIPAddress object.")
_CcwbRFChanQamIPAddress_Type = InetAddress
_CcwbRFChanQamIPAddress_Object = MibTableColumn
ccwbRFChanQamIPAddress = _CcwbRFChanQamIPAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 2, 1, 2),
    _CcwbRFChanQamIPAddress_Type()
)
ccwbRFChanQamIPAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccwbRFChanQamIPAddress.setStatus("current")
if mibBuilder.loadTexts:
    ccwbRFChanQamIPAddress.setDescription("The IP address of the edge QAM device or the CMTS cable interface which provides the physical RF channel. The IP address will be of the type represented by object ccwbRFChanQamIPAddressType.")
_CcwbRFChanQamMacAddress_Type = MacAddress
_CcwbRFChanQamMacAddress_Object = MibTableColumn
ccwbRFChanQamMacAddress = _CcwbRFChanQamMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 2, 1, 3),
    _CcwbRFChanQamMacAddress_Type()
)
ccwbRFChanQamMacAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccwbRFChanQamMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    ccwbRFChanQamMacAddress.setDescription("The MAC address of the edge QAM device or next hop router which might be present between the WCMTS and the edge QAM.")
_CcwbRFChanQamUdpPort_Type = InetPortNumber
_CcwbRFChanQamUdpPort_Object = MibTableColumn
ccwbRFChanQamUdpPort = _CcwbRFChanQamUdpPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 2, 1, 4),
    _CcwbRFChanQamUdpPort_Type()
)
ccwbRFChanQamUdpPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccwbRFChanQamUdpPort.setStatus("current")
if mibBuilder.loadTexts:
    ccwbRFChanQamUdpPort.setDescription("The port number on the edge QAM associated with this RF channel.")


class _CcwbRFChanQamTos_Type(Unsigned32):
    """Custom type ccwbRFChanQamTos based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CcwbRFChanQamTos_Type.__name__ = "Unsigned32"
_CcwbRFChanQamTos_Object = MibTableColumn
ccwbRFChanQamTos = _CcwbRFChanQamTos_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 2, 1, 5),
    _CcwbRFChanQamTos_Type()
)
ccwbRFChanQamTos.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccwbRFChanQamTos.setStatus("current")
if mibBuilder.loadTexts:
    ccwbRFChanQamTos.setDescription("The value of the TOS field in the IP header for all Ethernet frames destined for the given RF channel.")


class _CcwbRFChanQamVlanId_Type(Unsigned32):
    """Custom type ccwbRFChanQamVlanId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_CcwbRFChanQamVlanId_Type.__name__ = "Unsigned32"
_CcwbRFChanQamVlanId_Object = MibTableColumn
ccwbRFChanQamVlanId = _CcwbRFChanQamVlanId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 2, 1, 6),
    _CcwbRFChanQamVlanId_Type()
)
ccwbRFChanQamVlanId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccwbRFChanQamVlanId.setStatus("current")
if mibBuilder.loadTexts:
    ccwbRFChanQamVlanId.setDescription("The VLAN ID to be inserted in the Ethernet frames when using 802.1q frames instead of normal 802.1 frames for the given RF channel. The value of 0 indicates that 802.1 frames are being used and is not supported in setting this object.")


class _CcwbRFChanQamPriorityBits_Type(Unsigned32):
    """Custom type ccwbRFChanQamPriorityBits based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_CcwbRFChanQamPriorityBits_Type.__name__ = "Unsigned32"
_CcwbRFChanQamPriorityBits_Object = MibTableColumn
ccwbRFChanQamPriorityBits = _CcwbRFChanQamPriorityBits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 2, 1, 7),
    _CcwbRFChanQamPriorityBits_Type()
)
ccwbRFChanQamPriorityBits.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccwbRFChanQamPriorityBits.setStatus("current")
if mibBuilder.loadTexts:
    ccwbRFChanQamPriorityBits.setDescription("The priority bits used when inserting Ethernet 802.1q VLAN tags into the Ethernet frames destined for a given RF channel. Priority Bits (0=Best effort, 1=background, 2=spare, 3=excellent effort, 4=controlled load, 5=video, 6=voice, 7=network control).")


class _CcwbRFChanQamDepiRemoteId_Type(Unsigned32):
    """Custom type ccwbRFChanQamDepiRemoteId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CcwbRFChanQamDepiRemoteId_Type.__name__ = "Unsigned32"
_CcwbRFChanQamDepiRemoteId_Object = MibTableColumn
ccwbRFChanQamDepiRemoteId = _CcwbRFChanQamDepiRemoteId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 2, 1, 8),
    _CcwbRFChanQamDepiRemoteId_Type()
)
ccwbRFChanQamDepiRemoteId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccwbRFChanQamDepiRemoteId.setStatus("current")
if mibBuilder.loadTexts:
    ccwbRFChanQamDepiRemoteId.setDescription("The DEPI remote ID on edge QAM associated with this RF channel.")


class _CcwbRFChanQamDepiTunnel_Type(SnmpAdminString):
    """Custom type ccwbRFChanQamDepiTunnel based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CcwbRFChanQamDepiTunnel_Type.__name__ = "SnmpAdminString"
_CcwbRFChanQamDepiTunnel_Object = MibTableColumn
ccwbRFChanQamDepiTunnel = _CcwbRFChanQamDepiTunnel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 2, 1, 9),
    _CcwbRFChanQamDepiTunnel_Type()
)
ccwbRFChanQamDepiTunnel.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccwbRFChanQamDepiTunnel.setStatus("current")
if mibBuilder.loadTexts:
    ccwbRFChanQamDepiTunnel.setDescription("This object specifies the name of the DEPI tunnel which determines the DEPI data session configuration associated with this RF channel.")


class _CcwbRFChanQamTsid_Type(Unsigned32):
    """Custom type ccwbRFChanQamTsid based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CcwbRFChanQamTsid_Type.__name__ = "Unsigned32"
_CcwbRFChanQamTsid_Object = MibTableColumn
ccwbRFChanQamTsid = _CcwbRFChanQamTsid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 2, 1, 10),
    _CcwbRFChanQamTsid_Type()
)
ccwbRFChanQamTsid.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccwbRFChanQamTsid.setStatus("current")
if mibBuilder.loadTexts:
    ccwbRFChanQamTsid.setDescription("This object specifies the MPEG2 transport stream ID which is associated with this RF channel.")
_CcwbWBtoRFMappingTable_Object = MibTable
ccwbWBtoRFMappingTable = _CcwbWBtoRFMappingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 3)
)
if mibBuilder.loadTexts:
    ccwbWBtoRFMappingTable.setStatus("current")
if mibBuilder.loadTexts:
    ccwbWBtoRFMappingTable.setDescription("A wideband channel is a logical grouping of one or more physical RF channels over which Wideband MPEG-TS packets are carried. This table contains association information of the wideband channels to the RF channels that are available for the WCMTS.")
_CcwbWBtoRFMappingEntry_Object = MibTableRow
ccwbWBtoRFMappingEntry = _CcwbWBtoRFMappingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 3, 1)
)
ccwbWBtoRFMappingEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-CABLE-WIDEBAND-MIB", "ccwbRFChannelNum"),
)
if mibBuilder.loadTexts:
    ccwbWBtoRFMappingEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccwbWBtoRFMappingEntry.setDescription("An entry provides a list of attributes for a single association between a wideband channel and a RF channel. An entry in this table exists for each association between a wideband channel and RF channel on the WCMTS. It is indexed by the ifIndex of the wideband channel and entPhysicalIndex and ccwbRFChannelNum which represents the RF channel. This object may be modified or deleted once they are already created.")


class _CcwbWBtoRFBandwidth_Type(Gauge32):
    """Custom type ccwbWBtoRFBandwidth based on Gauge32"""
    defaultValue = 100

    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CcwbWBtoRFBandwidth_Type.__name__ = "Gauge32"
_CcwbWBtoRFBandwidth_Object = MibTableColumn
ccwbWBtoRFBandwidth = _CcwbWBtoRFBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 3, 1, 1),
    _CcwbWBtoRFBandwidth_Type()
)
ccwbWBtoRFBandwidth.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccwbWBtoRFBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    ccwbWBtoRFBandwidth.setUnits("percent")
if mibBuilder.loadTexts:
    ccwbWBtoRFBandwidth.setDescription("The percentage of the RF channel bandwidth allocated for this wideband channel.")


class _CcwbWBtoRFStorageType_Type(StorageType):
    """Custom type ccwbWBtoRFStorageType based on StorageType"""
    defaultValue = 2


_CcwbWBtoRFStorageType_Type.__name__ = "StorageType"
_CcwbWBtoRFStorageType_Object = MibTableColumn
ccwbWBtoRFStorageType = _CcwbWBtoRFStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 3, 1, 2),
    _CcwbWBtoRFStorageType_Type()
)
ccwbWBtoRFStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccwbWBtoRFStorageType.setStatus("current")
if mibBuilder.loadTexts:
    ccwbWBtoRFStorageType.setDescription("The storage type for this conceptual row.")
_CcwbWBtoRFRowStatus_Type = RowStatus
_CcwbWBtoRFRowStatus_Object = MibTableColumn
ccwbWBtoRFRowStatus = _CcwbWBtoRFRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 3, 1, 3),
    _CcwbWBtoRFRowStatus_Type()
)
ccwbWBtoRFRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccwbWBtoRFRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccwbWBtoRFRowStatus.setDescription("Controls and reflects the status of rows in this table. It can be used for creating and deleting entries in this table. The ccwbWBtoRFBandwidth must be valid for a row to be created. When ccwbWBtoRFRowStatus is 'active', the object ccwbWBtoRFBandwidth can be modified.")
_CcwbWBtoNBMappingTable_Object = MibTable
ccwbWBtoNBMappingTable = _CcwbWBtoNBMappingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 4)
)
if mibBuilder.loadTexts:
    ccwbWBtoNBMappingTable.setStatus("current")
if mibBuilder.loadTexts:
    ccwbWBtoNBMappingTable.setDescription("This table contains information of the mapping of the wideband channels to the Narrowband channels that are available on the WCMTS. The wideband protocol utilizes the existing narrowband downstream channel for carrying the MAC management and signaling messages and the associated narrowband upstream for return data traffic and signaling.")
_CcwbWBtoNBMappingEntry_Object = MibTableRow
ccwbWBtoNBMappingEntry = _CcwbWBtoNBMappingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 4, 1)
)
ccwbWBtoNBMappingEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-CABLE-WIDEBAND-MIB", "ccwbWBtoNBifIndexForNB"),
)
if mibBuilder.loadTexts:
    ccwbWBtoNBMappingEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccwbWBtoNBMappingEntry.setDescription("An entry provides a list of attributes for a association between a wideband channel and a narrowband channel. An entry in this table exists for each association between a wideband channel and narrowband channel on the WCMTS. The valid ifType for the ifIndex used here is, ciscoDocsCableWBDownstream(224).")
_CcwbWBtoNBifIndexForNB_Type = InterfaceIndex
_CcwbWBtoNBifIndexForNB_Object = MibTableColumn
ccwbWBtoNBifIndexForNB = _CcwbWBtoNBifIndexForNB_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 4, 1, 1),
    _CcwbWBtoNBifIndexForNB_Type()
)
ccwbWBtoNBifIndexForNB.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccwbWBtoNBifIndexForNB.setStatus("current")
if mibBuilder.loadTexts:
    ccwbWBtoNBifIndexForNB.setDescription("The ifIndex of the narrowband cable interface associated with this wideband channel.")


class _CcwbWBtoNBStorageType_Type(StorageType):
    """Custom type ccwbWBtoNBStorageType based on StorageType"""
    defaultValue = 2


_CcwbWBtoNBStorageType_Type.__name__ = "StorageType"
_CcwbWBtoNBStorageType_Object = MibTableColumn
ccwbWBtoNBStorageType = _CcwbWBtoNBStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 4, 1, 2),
    _CcwbWBtoNBStorageType_Type()
)
ccwbWBtoNBStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccwbWBtoNBStorageType.setStatus("current")
if mibBuilder.loadTexts:
    ccwbWBtoNBStorageType.setDescription("The storage type for this conceptual row.")
_CcwbWBtoNBRowStatus_Type = RowStatus
_CcwbWBtoNBRowStatus_Object = MibTableColumn
ccwbWBtoNBRowStatus = _CcwbWBtoNBRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 4, 1, 3),
    _CcwbWBtoNBRowStatus_Type()
)
ccwbWBtoNBRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccwbWBtoNBRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccwbWBtoNBRowStatus.setDescription("Controls and reflects the status of rows in this table. It can be used for creating and deleting entries in this table. The object ccwbWBtoNBifIndexForNB must be valid in order for row to be created.")
_CcwbWBBondGrpTable_Object = MibTable
ccwbWBBondGrpTable = _CcwbWBBondGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 5)
)
if mibBuilder.loadTexts:
    ccwbWBBondGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    ccwbWBBondGrpTable.setDescription("This table provides information about a Wideband BG interface, whether its configured to carry multicast or non-multicast traffic. For multicast the BG interface type is Secondary and for non-multicast its non-Secondary. Other objects could be added to this later in the future.")
_CcwbWBBondGrpEntry_Object = MibTableRow
ccwbWBBondGrpEntry = _CcwbWBBondGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 5, 1)
)
ccwbWBBondGrpEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    ccwbWBBondGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccwbWBBondGrpEntry.setDescription("An entry in this table provides information about each Wideband BG interface whose ifType is ciscoDocsCableWBDownstream(224).")
_CcwbWBBondGrpSecondary_Type = TruthValue
_CcwbWBBondGrpSecondary_Object = MibTableColumn
ccwbWBBondGrpSecondary = _CcwbWBBondGrpSecondary_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 5, 1, 1),
    _CcwbWBBondGrpSecondary_Type()
)
ccwbWBBondGrpSecondary.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccwbWBBondGrpSecondary.setStatus("current")
if mibBuilder.loadTexts:
    ccwbWBBondGrpSecondary.setDescription("This object has the value 'true(1)' if the WB interface(BG) is Seconday and the value 'false(2)' for non-Secondary.")
_CcwbWBCmStatusTable_Object = MibTable
ccwbWBCmStatusTable = _CcwbWBCmStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 6)
)
if mibBuilder.loadTexts:
    ccwbWBCmStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    ccwbWBCmStatusTable.setDescription("This table contains Wideband Cable Modem(WCM) connectivity state. A WCM connectivity state can be associated with multiple Wideband interfaces.")
_CcwbWBCmStatusEntry_Object = MibTableRow
ccwbWBCmStatusEntry = _CcwbWBCmStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 6, 1)
)
ccwbWBCmStatusEntry.setIndexNames(
    (0, "DOCS-IF-MIB", "docsIfCmtsCmStatusIndex"),
)
if mibBuilder.loadTexts:
    ccwbWBCmStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccwbWBCmStatusEntry.setDescription("Status information for a single Wideband Cable Modem. An entry in this table exists for each Wideband Cable Modem that is connected to the WCMTS.")


class _CcwbWBCmStatusValue_Type(Integer32):
    """Custom type ccwbWBCmStatusValue based on Integer32"""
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
              18,
              19,
              20,
              21,
              22,
              23,
              24,
              25,
              26,
              27,
              28,
              29,
              30,
              31,
              32,
              33,
              34,
              35,
              36,
              37,
              38,
              39)
        )
    )
    namedValues = NamedValues(
        *(("offline", 1),
          ("others", 2),
          ("initRangingRcvd", 3),
          ("initDhcpReqRcvd", 4),
          ("onlineNetAccessDisabled", 5),
          ("onlineKekAssigned", 6),
          ("onlineTekAssigned", 7),
          ("rejectBadMic", 8),
          ("rejectBadCos", 9),
          ("kekRejected", 10),
          ("tekRejected", 11),
          ("online", 12),
          ("initTftpPacketRcvd", 13),
          ("initTodRequestRcvd", 14),
          ("reset", 15),
          ("rangingInProgress", 16),
          ("dhcpGotIpAddr", 17),
          ("rejStaleConfig", 18),
          ("rejIpSpoof", 19),
          ("rejClassFail", 20),
          ("rejRegNack", 21),
          ("bpiKekExpired", 22),
          ("bpiTekExpired", 23),
          ("shutdown", 24),
          ("channelChgInitRangingRcvd", 25),
          ("channelChgRangingInProgress", 26),
          ("wbOnline", 27),
          ("wbOnlinePrivacy", 28),
          ("wbOnlineKekAssigned", 29),
          ("wbOnlineTekAssigned", 30),
          ("wbOnlineNetAccessDis", 31),
          ("wbKekReject", 32),
          ("wbTekReject", 33),
          ("wbNetAccessDisReject", 34),
          ("wbPrivacyEnabReject", 35),
          ("wbKekExpire", 36),
          ("wbTekExpire", 37),
          ("wbNetAccessDisExpire", 38),
          ("wbPrivacyEnabExpire", 39))
    )


_CcwbWBCmStatusValue_Type.__name__ = "Integer32"
_CcwbWBCmStatusValue_Object = MibTableColumn
ccwbWBCmStatusValue = _CcwbWBCmStatusValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 6, 1, 1),
    _CcwbWBCmStatusValue_Type()
)
ccwbWBCmStatusValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccwbWBCmStatusValue.setStatus("current")
if mibBuilder.loadTexts:
    ccwbWBCmStatusValue.setDescription("Current WB Cable Modem connectivity state, as specified in the RF Interface Specification. Returned status information is the WCM status as assumed by the WCMTS, and indicates the following events: The enumerations are: offline(1) : modem considered offline. others(2) : states is in ccwbWBCmStatusValue. initRangingRcvd(3) : modem sent initial ranging. initDhcpReqRcvd(4) : dhcp request received. onlineNetAccessDisabled(5): modem registered, but network access for the WCM is disabled. onlineKekAssigned(6) : modem registered, BPI enabled and KEK assigned. onlineTekAssigned(7) : modem registered, BPI enabled and TEK assigned. rejectBadMic(8) : modem did attempt to register but registration was refused due to bad mic. rejectBadCos(9) : modem did attempt to register but registration was refused due to bad COS. kekRejected(10) : KEK modem key assignment rejected. tekRejected(11) : TEK modem key assignment rejected. online(12) : modem registered, enabled for data. initTftpPacketRcvd(13) : tftp packet received and option file transfer started. initTodRquestRcvd(14) : Time of the Day (TOD) request received. reset(15) : modem is resetting. rangingInProgress(16) : initial ranging is in progress. dhcpGotIpAddr(17) : modem has got an IP address rejStaleConfig(18) : modem did attempt to register but registration was refused due to stale Config. rejIpSpoof(19) : modem did attempt to register but registration was refused due to IP Spoof. rejClassFail(20) : modem did attempt to register but registration was refused due to Class failure. rejRegNack(21) : modem did attempt to register but no acknowledgement was received. bpiKekExpired(22) : KEK modem key assignment expired. bpiTekExpired(23) : TEK modem key assignment expired. shutdown(24) : modem is in shutdown state. channelChgInitRangingRcvd(25) : modem sent initial ranging during channel change. channelChgRangingInProgress(26) : initial ranging is in progress during channel change. wbOnline(27) : Wideband modem is online. wbOnlinePrivacy(28) : Wideband modem is online Privacy enabled. wbOnlineKekAssigned(29) : Wideband modem is online and KEK assigned. wbOnlineTekAssigned(30) : Wideband modem is online and TEK assigned. wbOnlineNetAccessDis(31) : Wideband modem registered but Network access disabled. wbKekReject(32) : KEK wideband modem key assignment rejected. wbTekReject(33) : TEK wideband modem key assignment rejected. wbNetAccessDisReject(34) : wideband modem rejected - Net access disabled. wbPrivacyEnabReject(35) : wideband modem rejected Privacy enabled. wbKekExpire(36) : KEK Wideband modem key assignment expired. wbTekExpire(37) : TEK wideband modem key assignment rejected. wbNetAccessDisExpire(38) : wideband modem expire - Network access disabled. wbPrivacyEnabExpire(39) : wideband modem expire - Privacy enabled. This ccwbWBCmStatusValue could return initRangingRcvd(3) or rangingInProgress(16) when the ccwbWBCmStatusValue is ranging(2). This ccwbWBCmStatusValue will return others(2) when the ccwbWBCmStatusValue states is either rangingAborted(3), rangingComplete(4), and ipComplete(5). This ccwbWBCmStatusValue could return wbonline(27), or onlineNetAccessDisabled(5) for WCM with BPI disabled, or onlineNetAccessDisabled(5) or onlineTekAssigned(7) for WCM with BPI enabled, when the ccwbWBCmStatusValue is registrationComplete(6). This ccwbWBCmStatusValue could return either rejectBadMic(8), rejectBadCos(9) rejStaleConfig(19) or rejRegNack(22) when the ccwbWBCmStatusValue is accessDenied(7) for possible reasons of cable modem registration abort. This ccwbWBCmStatusValue could return either onlineKekAssigned(6), kekRejected(10), tekRejected(11), or online(12) for the WCM with BPI enabled when the ccwbWBCmStatusValue is registeredBPIInitializing(9). The state rejectBadCos(9) is not applicable for DOCSIS1.1 modems. The WCMTS only needs to report states it is able to detect.")
_CcwbWBCmStatusExtTable_Object = MibTable
ccwbWBCmStatusExtTable = _CcwbWBCmStatusExtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 7)
)
if mibBuilder.loadTexts:
    ccwbWBCmStatusExtTable.setStatus("current")
if mibBuilder.loadTexts:
    ccwbWBCmStatusExtTable.setDescription("An entry in this table exists for each Wideband Cable Modem which links to one or more WB interface.")
_CcwbWBCmStatusExtEntry_Object = MibTableRow
ccwbWBCmStatusExtEntry = _CcwbWBCmStatusExtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 7, 1)
)
ccwbWBCmStatusExtEntry.setIndexNames(
    (0, "DOCS-IF-MIB", "docsIfCmtsCmStatusIndex"),
    (0, "CISCO-CABLE-WIDEBAND-MIB", "ccwbWBCmStatusExtIndex"),
)
if mibBuilder.loadTexts:
    ccwbWBCmStatusExtEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccwbWBCmStatusExtEntry.setDescription("This entry exists for each Wideband Cable Modem(WCM) which links to one or more WB interface.")


class _CcwbWBCmStatusExtIndex_Type(Integer32):
    """Custom type ccwbWBCmStatusExtIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CcwbWBCmStatusExtIndex_Type.__name__ = "Integer32"
_CcwbWBCmStatusExtIndex_Object = MibTableColumn
ccwbWBCmStatusExtIndex = _CcwbWBCmStatusExtIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 7, 1, 1),
    _CcwbWBCmStatusExtIndex_Type()
)
ccwbWBCmStatusExtIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccwbWBCmStatusExtIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccwbWBCmStatusExtIndex.setDescription("The value of this object uniquely identifies an association between a WCM and a BG.")
_CcwbWBCmWBIfindex_Type = InterfaceIndex
_CcwbWBCmWBIfindex_Object = MibTableColumn
ccwbWBCmWBIfindex = _CcwbWBCmWBIfindex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 7, 1, 2),
    _CcwbWBCmWBIfindex_Type()
)
ccwbWBCmWBIfindex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccwbWBCmWBIfindex.setStatus("current")
if mibBuilder.loadTexts:
    ccwbWBCmWBIfindex.setDescription("ifIndex of the wideband channel associated with the WCM.")
_CcwbFiberNodeDescrTable_Object = MibTable
ccwbFiberNodeDescrTable = _CcwbFiberNodeDescrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 8)
)
if mibBuilder.loadTexts:
    ccwbFiberNodeDescrTable.setStatus("current")
if mibBuilder.loadTexts:
    ccwbFiberNodeDescrTable.setDescription("This table contains the description of a Fiber Node on a CMTS. An entry in this table exists for each FiberNode ID.")
_CcwbFiberNodeDescrEntry_Object = MibTableRow
ccwbFiberNodeDescrEntry = _CcwbFiberNodeDescrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 8, 1)
)
ccwbFiberNodeDescrEntry.setIndexNames(
    (0, "CISCO-CABLE-WIDEBAND-MIB", "ccwbFiberNodeID"),
)
if mibBuilder.loadTexts:
    ccwbFiberNodeDescrEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccwbFiberNodeDescrEntry.setDescription("This entry provides the description of each fiber node on the CMTS and it is part of the Fiber node configuration.")


class _CcwbFiberNodeDescription_Type(SnmpAdminString):
    """Custom type ccwbFiberNodeDescription based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 80),
    )


_CcwbFiberNodeDescription_Type.__name__ = "SnmpAdminString"
_CcwbFiberNodeDescription_Object = MibTableColumn
ccwbFiberNodeDescription = _CcwbFiberNodeDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 8, 1, 1),
    _CcwbFiberNodeDescription_Type()
)
ccwbFiberNodeDescription.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccwbFiberNodeDescription.setStatus("current")
if mibBuilder.loadTexts:
    ccwbFiberNodeDescription.setDescription("This object contains the user configured description string of the fiber node.")


class _CcwbFiberNodeDescrStorageType_Type(StorageType):
    """Custom type ccwbFiberNodeDescrStorageType based on StorageType"""
    defaultValue = 2


_CcwbFiberNodeDescrStorageType_Type.__name__ = "StorageType"
_CcwbFiberNodeDescrStorageType_Object = MibTableColumn
ccwbFiberNodeDescrStorageType = _CcwbFiberNodeDescrStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 8, 1, 2),
    _CcwbFiberNodeDescrStorageType_Type()
)
ccwbFiberNodeDescrStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccwbFiberNodeDescrStorageType.setStatus("current")
if mibBuilder.loadTexts:
    ccwbFiberNodeDescrStorageType.setDescription("The storage type for this conceptual row.")
_CcwbFiberNodeDescrRowStatus_Type = RowStatus
_CcwbFiberNodeDescrRowStatus_Object = MibTableColumn
ccwbFiberNodeDescrRowStatus = _CcwbFiberNodeDescrRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 8, 1, 3),
    _CcwbFiberNodeDescrRowStatus_Type()
)
ccwbFiberNodeDescrRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccwbFiberNodeDescrRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccwbFiberNodeDescrRowStatus.setDescription("Controls and reflects the status of rows in this table. It can be used for creating and deleting entries in this table. ccwbFiberNodeDescription must not be null in order for row to be created.")
_CcwbFiberNodeTable_Object = MibTable
ccwbFiberNodeTable = _CcwbFiberNodeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 9)
)
if mibBuilder.loadTexts:
    ccwbFiberNodeTable.setStatus("current")
if mibBuilder.loadTexts:
    ccwbFiberNodeTable.setDescription("This table provides configuration information of each Fiber node. It will provide topology information of each Fiber node, which includes information such as, Narrowband and Wideband QAMs.")
_CcwbFiberNodeEntry_Object = MibTableRow
ccwbFiberNodeEntry = _CcwbFiberNodeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 9, 1)
)
ccwbFiberNodeEntry.setIndexNames(
    (0, "CISCO-CABLE-WIDEBAND-MIB", "ccwbFiberNodeID"),
    (0, "CISCO-CABLE-WIDEBAND-MIB", "ccwbFiberNodeGlobRFID"),
)
if mibBuilder.loadTexts:
    ccwbFiberNodeEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccwbFiberNodeEntry.setDescription("An entry in this table exists for each FiberNode ID that is in use. It uses two indices, i.e. ccwbFiberNodeID which is the Fiber node ID, and ccwbFiberNodeGlobRFID, which is the combined bit mask of Narrowband RF channels and Wideband rf-ports(rf-channels).")


class _CcwbFiberNodeID_Type(Unsigned32):
    """Custom type ccwbFiberNodeID based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000),
    )


_CcwbFiberNodeID_Type.__name__ = "Unsigned32"
_CcwbFiberNodeID_Object = MibTableColumn
ccwbFiberNodeID = _CcwbFiberNodeID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 9, 1, 1),
    _CcwbFiberNodeID_Type()
)
ccwbFiberNodeID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccwbFiberNodeID.setStatus("current")
if mibBuilder.loadTexts:
    ccwbFiberNodeID.setDescription("This object represents the Fiber node ID. Each Fiber node configuration on the CMTS is assigned a unique Fiber node ID.")


class _CcwbFiberNodeGlobRFID_Type(Unsigned32):
    """Custom type ccwbFiberNodeGlobRFID based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1024),
    )


_CcwbFiberNodeGlobRFID_Type.__name__ = "Unsigned32"
_CcwbFiberNodeGlobRFID_Object = MibTableColumn
ccwbFiberNodeGlobRFID = _CcwbFiberNodeGlobRFID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 9, 1, 2),
    _CcwbFiberNodeGlobRFID_Type()
)
ccwbFiberNodeGlobRFID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccwbFiberNodeGlobRFID.setStatus("current")
if mibBuilder.loadTexts:
    ccwbFiberNodeGlobRFID.setDescription("This is the RF ID of both Narrowband and Wideband QAMs(rf-channels) combined.")


class _CcwbFiberNodeNBIfIndx_Type(InterfaceIndexOrZero):
    """Custom type ccwbFiberNodeNBIfIndx based on InterfaceIndexOrZero"""
    defaultValue = 0


_CcwbFiberNodeNBIfIndx_Type.__name__ = "InterfaceIndexOrZero"
_CcwbFiberNodeNBIfIndx_Object = MibTableColumn
ccwbFiberNodeNBIfIndx = _CcwbFiberNodeNBIfIndx_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 9, 1, 3),
    _CcwbFiberNodeNBIfIndx_Type()
)
ccwbFiberNodeNBIfIndx.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccwbFiberNodeNBIfIndx.setStatus("current")
if mibBuilder.loadTexts:
    ccwbFiberNodeNBIfIndx.setDescription("This object represents the Narrowband Ifindex of the RF downstream channel which is part of the Fiber node configuation.")


class _CcwbFiberNodeWBContlrPhyIndx_Type(PhysicalIndexOrZero):
    """Custom type ccwbFiberNodeWBContlrPhyIndx based on PhysicalIndexOrZero"""
    defaultValue = 0


_CcwbFiberNodeWBContlrPhyIndx_Type.__name__ = "PhysicalIndexOrZero"
_CcwbFiberNodeWBContlrPhyIndx_Object = MibTableColumn
ccwbFiberNodeWBContlrPhyIndx = _CcwbFiberNodeWBContlrPhyIndx_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 9, 1, 4),
    _CcwbFiberNodeWBContlrPhyIndx_Type()
)
ccwbFiberNodeWBContlrPhyIndx.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccwbFiberNodeWBContlrPhyIndx.setStatus("current")
if mibBuilder.loadTexts:
    ccwbFiberNodeWBContlrPhyIndx.setDescription("This object represents the entity physical index of Wideband controller card. This card contains the RF port which is part of the ccwbFiberNodeGlobRFID bit mask. A value of zero means the index is invalid. ccwbFiberNodeWBRFPort and ccwbFiberNodeWBContlrPhyIndx are mutually inclusive.")


class _CcwbFiberNodeWBRFPort_Type(Integer32):
    """Custom type ccwbFiberNodeWBRFPort based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1024),
    )


_CcwbFiberNodeWBRFPort_Type.__name__ = "Integer32"
_CcwbFiberNodeWBRFPort_Object = MibTableColumn
ccwbFiberNodeWBRFPort = _CcwbFiberNodeWBRFPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 9, 1, 5),
    _CcwbFiberNodeWBRFPort_Type()
)
ccwbFiberNodeWBRFPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccwbFiberNodeWBRFPort.setStatus("current")
if mibBuilder.loadTexts:
    ccwbFiberNodeWBRFPort.setDescription("This object represents the RF downstream channel IDs (rf-ports) of the wideband controller card. Each Wideband controller can have 24 RF channels. ccwbFiberNodeWBRFPort and ccwbFiberNodeWBContlrPhyIndx are mutually inclusive.")


class _CcwbFiberNodeStorageType_Type(StorageType):
    """Custom type ccwbFiberNodeStorageType based on StorageType"""
    defaultValue = 2


_CcwbFiberNodeStorageType_Type.__name__ = "StorageType"
_CcwbFiberNodeStorageType_Object = MibTableColumn
ccwbFiberNodeStorageType = _CcwbFiberNodeStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 9, 1, 6),
    _CcwbFiberNodeStorageType_Type()
)
ccwbFiberNodeStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccwbFiberNodeStorageType.setStatus("current")
if mibBuilder.loadTexts:
    ccwbFiberNodeStorageType.setDescription("The storage type for this conceptual row.")
_CcwbFiberNodeRowStatus_Type = RowStatus
_CcwbFiberNodeRowStatus_Object = MibTableColumn
ccwbFiberNodeRowStatus = _CcwbFiberNodeRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 9, 1, 7),
    _CcwbFiberNodeRowStatus_Type()
)
ccwbFiberNodeRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccwbFiberNodeRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccwbFiberNodeRowStatus.setDescription("Controls and reflects the status of rows in this table. It can be used for creating and deleting entries in this table.")


class _CcwbRFChanUtilInterval_Type(Unsigned32):
    """Custom type ccwbRFChanUtilInterval based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 86400),
    )


_CcwbRFChanUtilInterval_Type.__name__ = "Unsigned32"
_CcwbRFChanUtilInterval_Object = MibScalar
ccwbRFChanUtilInterval = _CcwbRFChanUtilInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 10),
    _CcwbRFChanUtilInterval_Type()
)
ccwbRFChanUtilInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccwbRFChanUtilInterval.setStatus("current")
if mibBuilder.loadTexts:
    ccwbRFChanUtilInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    ccwbRFChanUtilInterval.setDescription("The time interval in seconds over which the RF channels utilization index is calculated. All RF channels use the same interval. Setting a value of zero disables utilization reporting. This value should be persisted accross CMTS reinitializations.")
_CcwbSFPLinkTrapEnable_Type = TruthValue
_CcwbSFPLinkTrapEnable_Object = MibScalar
ccwbSFPLinkTrapEnable = _CcwbSFPLinkTrapEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 1, 11),
    _CcwbSFPLinkTrapEnable_Type()
)
ccwbSFPLinkTrapEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccwbSFPLinkTrapEnable.setStatus("current")
if mibBuilder.loadTexts:
    ccwbSFPLinkTrapEnable.setDescription("This object specifies whether ccwbSFPLinkDownNotification and ccwbSFPLinkUpNotification are generated.")
_CiscoCableWidebandMIBConform_ObjectIdentity = ObjectIdentity
ciscoCableWidebandMIBConform = _CiscoCableWidebandMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 2)
)
_CiscoCableWidebandMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoCableWidebandMIBCompliances = _CiscoCableWidebandMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 2, 1)
)
_CiscoCableWidebandMIBGroups_ObjectIdentity = ObjectIdentity
ciscoCableWidebandMIBGroups = _CiscoCableWidebandMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 2, 2)
)
ccwbRFChannelEntry.registerAugmentions(
    ("CISCO-CABLE-WIDEBAND-MIB",
     "ccwbRFChannelQamEntry")
)
ccwbRFChannelQamEntry.setIndexNames(*ccwbRFChannelEntry.getIndexNames())

# Managed Objects groups

ccwbWidebandObjGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 2, 2, 1)
)
ccwbWidebandObjGroup.setObjects(
      *(("CISCO-CABLE-WIDEBAND-MIB", "ccwbRFChannelFrequency"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbRFChannelWidth"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbRFChannelModulation"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbRFChannelAnnex"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbRFChannelStorageType"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbRFChannelRowStatus"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbRFChannelMpegPkts"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbRFChanQamIPAddressType"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbRFChanQamIPAddress"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbRFChanQamMacAddress"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbRFChanQamUdpPort"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbRFChanQamTos"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbRFChanQamVlanId"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbRFChanQamPriorityBits"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbWBtoRFBandwidth"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbWBtoRFStorageType"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbWBtoRFRowStatus"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbWBtoNBStorageType"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbWBtoNBRowStatus"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbWBBondGrpSecondary"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbWBCmStatusValue"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbWBCmWBIfindex"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbFiberNodeDescription"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbFiberNodeDescrStorageType"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbFiberNodeDescrRowStatus"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbFiberNodeNBIfIndx"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbFiberNodeWBContlrPhyIndx"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbFiberNodeWBRFPort"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbFiberNodeStorageType"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbFiberNodeRowStatus"))
)
if mibBuilder.loadTexts:
    ccwbWidebandObjGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccwbWidebandObjGroup.setDescription("Group of objects implemented in WCMTS providing for Wideband DOCSIS feature.")

ccwbWidebandObjGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 2, 2, 2)
)
ccwbWidebandObjGroupSup1.setObjects(
      *(("CISCO-CABLE-WIDEBAND-MIB", "ccwbRFChannelUtilization"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbRFChanUtilInterval"))
)
if mibBuilder.loadTexts:
    ccwbWidebandObjGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    ccwbWidebandObjGroupSup1.setDescription("Group of objects implemented in WCMTS for RF channel utilization calculation.")

ccwbWidebandObjGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 2, 2, 3)
)
ccwbWidebandObjGroupRev1.setObjects(
      *(("CISCO-CABLE-WIDEBAND-MIB", "ccwbRFChannelFrequencyRev1"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbRFChannelWidth"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbRFChannelModulation"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbRFChannelAnnex"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbRFChannelStorageType"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbRFChannelRowStatus"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbRFChannelMpegPkts"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbRFChanQamIPAddressType"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbRFChanQamIPAddress"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbRFChanQamMacAddress"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbRFChanQamUdpPort"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbRFChanQamTos"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbRFChanQamVlanId"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbRFChanQamPriorityBits"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbRFChanQamDepiRemoteId"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbWBtoRFBandwidth"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbWBtoRFStorageType"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbWBtoRFRowStatus"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbWBtoNBStorageType"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbWBtoNBRowStatus"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbWBBondGrpSecondary"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbWBCmStatusValue"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbWBCmWBIfindex"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbFiberNodeDescription"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbFiberNodeDescrStorageType"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbFiberNodeDescrRowStatus"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbFiberNodeNBIfIndx"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbFiberNodeWBContlrPhyIndx"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbFiberNodeWBRFPort"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbFiberNodeStorageType"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbFiberNodeRowStatus"))
)
if mibBuilder.loadTexts:
    ccwbWidebandObjGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ccwbWidebandObjGroupRev1.setDescription("Group of objects implemented in WCMTS providing for Wideband DOCSIS feature.")

ccwbWidebandObjGroupSup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 2, 2, 4)
)
ccwbWidebandObjGroupSup2.setObjects(
      *(("CISCO-CABLE-WIDEBAND-MIB", "ccwbRFChanQamDepiTunnel"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbRFChanQamTsid"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbSFPLinkTrapEnable"))
)
if mibBuilder.loadTexts:
    ccwbWidebandObjGroupSup2.setStatus("current")
if mibBuilder.loadTexts:
    ccwbWidebandObjGroupSup2.setDescription("Group of objects implemented in WCMTS for SFP Port information.")


# Notification objects

ccwbSFPLinkDownNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 0, 1)
)
ccwbSFPLinkDownNotification.setObjects(
    ("ENTITY-MIB", "entPhysicalName")
)
if mibBuilder.loadTexts:
    ccwbSFPLinkDownNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccwbSFPLinkDownNotification.setDescription("This notification is generated when link of SFP port is lost. entPhysicalName identifies the SFP port.")

ccwbSFPLinkUpNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 0, 2)
)
ccwbSFPLinkUpNotification.setObjects(
    ("ENTITY-MIB", "entPhysicalName")
)
if mibBuilder.loadTexts:
    ccwbSFPLinkUpNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccwbSFPLinkUpNotification.setDescription("This notification is generated when link of SFP port is up. entPhysicalName identifies the SFP port.")


# Notifications groups

ccwbWidebandNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 2, 2, 5)
)
ccwbWidebandNotifGroup.setObjects(
      *(("CISCO-CABLE-WIDEBAND-MIB", "ccwbSFPLinkDownNotification"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbSFPLinkUpNotification"))
)
if mibBuilder.loadTexts:
    ccwbWidebandNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccwbWidebandNotifGroup.setDescription("A collection of notifications which provides SFP linkup/linkdown state.")


# Agent capabilities


# Module compliance

ciscoCableWidebandMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 2, 1, 1)
)
ciscoCableWidebandMIBCompliance.setObjects(
    ("CISCO-CABLE-WIDEBAND-MIB", "ccwbWidebandObjGroup")
)
if mibBuilder.loadTexts:
    ciscoCableWidebandMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoCableWidebandMIBCompliance.setDescription("The compliance statement for WCMTS devices that implement the Wideband DOCSIS feature.")

ciscoCableWidebandMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 2, 1, 2)
)
ciscoCableWidebandMIBComplianceRev1.setObjects(
      *(("CISCO-CABLE-WIDEBAND-MIB", "ccwbWidebandObjGroup"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbWidebandObjGroupSup1"))
)
if mibBuilder.loadTexts:
    ciscoCableWidebandMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoCableWidebandMIBComplianceRev1.setDescription("The compliance statement for WCMTS devices that implement the Wideband DOCSIS feature.")

ciscoCableWidebandMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 2, 1, 3)
)
ciscoCableWidebandMIBComplianceRev2.setObjects(
      *(("CISCO-CABLE-WIDEBAND-MIB", "ccwbWidebandObjGroupRev1"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbWidebandObjGroupSup1"))
)
if mibBuilder.loadTexts:
    ciscoCableWidebandMIBComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoCableWidebandMIBComplianceRev2.setDescription("The compliance statement for WCMTS devices that implement the Wideband DOCSIS feature.")

ciscoCableWidebandMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 479, 2, 1, 4)
)
ciscoCableWidebandMIBComplianceRev3.setObjects(
      *(("CISCO-CABLE-WIDEBAND-MIB", "ccwbWidebandObjGroupRev1"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbWidebandObjGroupSup1"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbWidebandObjGroupSup2"),
        ("CISCO-CABLE-WIDEBAND-MIB", "ccwbWidebandNotifGroup"))
)
if mibBuilder.loadTexts:
    ciscoCableWidebandMIBComplianceRev3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCableWidebandMIBComplianceRev3.setDescription("The compliance statement for WCMTS devices that implement the Wideband DOCSIS feature.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CABLE-WIDEBAND-MIB",
    **{"ciscoCableWidebandMIB": ciscoCableWidebandMIB,
       "ciscoCableWidebandMIBNotifs": ciscoCableWidebandMIBNotifs,
       "ccwbSFPLinkDownNotification": ccwbSFPLinkDownNotification,
       "ccwbSFPLinkUpNotification": ccwbSFPLinkUpNotification,
       "ciscoCableWidebandMIBObjects": ciscoCableWidebandMIBObjects,
       "ccwbRFChannelTable": ccwbRFChannelTable,
       "ccwbRFChannelEntry": ccwbRFChannelEntry,
       "ccwbRFChannelNum": ccwbRFChannelNum,
       "ccwbRFChannelFrequency": ccwbRFChannelFrequency,
       "ccwbRFChannelWidth": ccwbRFChannelWidth,
       "ccwbRFChannelModulation": ccwbRFChannelModulation,
       "ccwbRFChannelAnnex": ccwbRFChannelAnnex,
       "ccwbRFChannelMpegPkts": ccwbRFChannelMpegPkts,
       "ccwbRFChannelStorageType": ccwbRFChannelStorageType,
       "ccwbRFChannelRowStatus": ccwbRFChannelRowStatus,
       "ccwbRFChannelUtilization": ccwbRFChannelUtilization,
       "ccwbRFChannelFrequencyRev1": ccwbRFChannelFrequencyRev1,
       "ccwbRFChannelQamTable": ccwbRFChannelQamTable,
       "ccwbRFChannelQamEntry": ccwbRFChannelQamEntry,
       "ccwbRFChanQamIPAddressType": ccwbRFChanQamIPAddressType,
       "ccwbRFChanQamIPAddress": ccwbRFChanQamIPAddress,
       "ccwbRFChanQamMacAddress": ccwbRFChanQamMacAddress,
       "ccwbRFChanQamUdpPort": ccwbRFChanQamUdpPort,
       "ccwbRFChanQamTos": ccwbRFChanQamTos,
       "ccwbRFChanQamVlanId": ccwbRFChanQamVlanId,
       "ccwbRFChanQamPriorityBits": ccwbRFChanQamPriorityBits,
       "ccwbRFChanQamDepiRemoteId": ccwbRFChanQamDepiRemoteId,
       "ccwbRFChanQamDepiTunnel": ccwbRFChanQamDepiTunnel,
       "ccwbRFChanQamTsid": ccwbRFChanQamTsid,
       "ccwbWBtoRFMappingTable": ccwbWBtoRFMappingTable,
       "ccwbWBtoRFMappingEntry": ccwbWBtoRFMappingEntry,
       "ccwbWBtoRFBandwidth": ccwbWBtoRFBandwidth,
       "ccwbWBtoRFStorageType": ccwbWBtoRFStorageType,
       "ccwbWBtoRFRowStatus": ccwbWBtoRFRowStatus,
       "ccwbWBtoNBMappingTable": ccwbWBtoNBMappingTable,
       "ccwbWBtoNBMappingEntry": ccwbWBtoNBMappingEntry,
       "ccwbWBtoNBifIndexForNB": ccwbWBtoNBifIndexForNB,
       "ccwbWBtoNBStorageType": ccwbWBtoNBStorageType,
       "ccwbWBtoNBRowStatus": ccwbWBtoNBRowStatus,
       "ccwbWBBondGrpTable": ccwbWBBondGrpTable,
       "ccwbWBBondGrpEntry": ccwbWBBondGrpEntry,
       "ccwbWBBondGrpSecondary": ccwbWBBondGrpSecondary,
       "ccwbWBCmStatusTable": ccwbWBCmStatusTable,
       "ccwbWBCmStatusEntry": ccwbWBCmStatusEntry,
       "ccwbWBCmStatusValue": ccwbWBCmStatusValue,
       "ccwbWBCmStatusExtTable": ccwbWBCmStatusExtTable,
       "ccwbWBCmStatusExtEntry": ccwbWBCmStatusExtEntry,
       "ccwbWBCmStatusExtIndex": ccwbWBCmStatusExtIndex,
       "ccwbWBCmWBIfindex": ccwbWBCmWBIfindex,
       "ccwbFiberNodeDescrTable": ccwbFiberNodeDescrTable,
       "ccwbFiberNodeDescrEntry": ccwbFiberNodeDescrEntry,
       "ccwbFiberNodeDescription": ccwbFiberNodeDescription,
       "ccwbFiberNodeDescrStorageType": ccwbFiberNodeDescrStorageType,
       "ccwbFiberNodeDescrRowStatus": ccwbFiberNodeDescrRowStatus,
       "ccwbFiberNodeTable": ccwbFiberNodeTable,
       "ccwbFiberNodeEntry": ccwbFiberNodeEntry,
       "ccwbFiberNodeID": ccwbFiberNodeID,
       "ccwbFiberNodeGlobRFID": ccwbFiberNodeGlobRFID,
       "ccwbFiberNodeNBIfIndx": ccwbFiberNodeNBIfIndx,
       "ccwbFiberNodeWBContlrPhyIndx": ccwbFiberNodeWBContlrPhyIndx,
       "ccwbFiberNodeWBRFPort": ccwbFiberNodeWBRFPort,
       "ccwbFiberNodeStorageType": ccwbFiberNodeStorageType,
       "ccwbFiberNodeRowStatus": ccwbFiberNodeRowStatus,
       "ccwbRFChanUtilInterval": ccwbRFChanUtilInterval,
       "ccwbSFPLinkTrapEnable": ccwbSFPLinkTrapEnable,
       "ciscoCableWidebandMIBConform": ciscoCableWidebandMIBConform,
       "ciscoCableWidebandMIBCompliances": ciscoCableWidebandMIBCompliances,
       "ciscoCableWidebandMIBCompliance": ciscoCableWidebandMIBCompliance,
       "ciscoCableWidebandMIBComplianceRev1": ciscoCableWidebandMIBComplianceRev1,
       "ciscoCableWidebandMIBComplianceRev2": ciscoCableWidebandMIBComplianceRev2,
       "ciscoCableWidebandMIBComplianceRev3": ciscoCableWidebandMIBComplianceRev3,
       "ciscoCableWidebandMIBGroups": ciscoCableWidebandMIBGroups,
       "ccwbWidebandObjGroup": ccwbWidebandObjGroup,
       "ccwbWidebandObjGroupSup1": ccwbWidebandObjGroupSup1,
       "ccwbWidebandObjGroupRev1": ccwbWidebandObjGroupRev1,
       "ccwbWidebandObjGroupSup2": ccwbWidebandObjGroupSup2,
       "ccwbWidebandNotifGroup": ccwbWidebandNotifGroup}
)
