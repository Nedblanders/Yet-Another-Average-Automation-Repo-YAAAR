# SNMP MIB module (CISCO-WAN-T38-FAXRELAY-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WAN-T38-FAXRELAY-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:21:00 2026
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

(ciscoWan,) = mibBuilder.importSymbols(
    "CISCOWAN-SMI",
    "ciscoWan")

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

ciscoWanT38FaxRelayMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 19)
)
if mibBuilder.loadTexts:
    ciscoWanT38FaxRelayMIB.setRevisions(
        ("2004-02-19 00:00",
         "2002-06-01 00:00",
         "2002-04-12 15:00")
    )
if mibBuilder.loadTexts:
    ciscoWanT38FaxRelayMIB.setLastUpdated("200402190000Z")
if mibBuilder.loadTexts:
    ciscoWanT38FaxRelayMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoWanT38FaxRelayMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-voice@cisco.com")
if mibBuilder.loadTexts:
    ciscoWanT38FaxRelayMIB.setDescription("The MIB module for configuring T.38 fax relay protocol parameters. This MIB will be used in VoIP(Voice over IP) applications. ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoWanT38FaxRelayMIBObjects_ObjectIdentity = ObjectIdentity
ciscoWanT38FaxRelayMIBObjects = _CiscoWanT38FaxRelayMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 19, 1)
)
_T38FaxRelayGrp_ObjectIdentity = ObjectIdentity
t38FaxRelayGrp = _T38FaxRelayGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 19, 1, 1)
)
_T38FaxRelayGrpTable_Object = MibTable
t38FaxRelayGrpTable = _T38FaxRelayGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 19, 1, 1, 1)
)
if mibBuilder.loadTexts:
    t38FaxRelayGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    t38FaxRelayGrpTable.setDescription("This table contains configuration information about various fax relay parameters used in VoIP calls on voice interface. ")
_T38FaxRelayGrpEntry_Object = MibTableRow
t38FaxRelayGrpEntry = _T38FaxRelayGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 19, 1, 1, 1, 1)
)
t38FaxRelayGrpEntry.setIndexNames(
    (0, "CISCO-WAN-T38-FAXRELAY-MIB", "t38vismDs1Number"),
)
if mibBuilder.loadTexts:
    t38FaxRelayGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    t38FaxRelayGrpEntry.setDescription("An entry is created when a DS1 interface is configured. An entry is deleted when a DS1 interface is removed. All configurations information in an entry is applied to a VoIP call when the VoIP call is placed on the DS1 interface. ")


class _T38vismDs1Number_Type(Integer32):
    """Custom type t38vismDs1Number based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_T38vismDs1Number_Type.__name__ = "Integer32"
_T38vismDs1Number_Object = MibTableColumn
t38vismDs1Number = _T38vismDs1Number_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 19, 1, 1, 1, 1, 1),
    _T38vismDs1Number_Type()
)
t38vismDs1Number.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    t38vismDs1Number.setStatus("current")
if mibBuilder.loadTexts:
    t38vismDs1Number.setDescription("This object identifies the unique DS1 value for a T1/E1 interface. ")


class _T38MaxFaxTxRate_Type(Integer32):
    """Custom type t38MaxFaxTxRate based on Integer32"""
    defaultValue = 6

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("fx2400bps", 1),
          ("fx4800bps", 2),
          ("fx7200bps", 3),
          ("fx9600bps", 4),
          ("fx12000bps", 5),
          ("fx14400bps", 6))
    )


_T38MaxFaxTxRate_Type.__name__ = "Integer32"
_T38MaxFaxTxRate_Object = MibTableColumn
t38MaxFaxTxRate = _T38MaxFaxTxRate_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 19, 1, 1, 1, 1, 2),
    _T38MaxFaxTxRate_Type()
)
t38MaxFaxTxRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    t38MaxFaxTxRate.setStatus("current")
if mibBuilder.loadTexts:
    t38MaxFaxTxRate.setDescription("This object is used for configuring the maximum fax transmission rate. 'fx2400bps' - maximum transmission rate in 2400 bps. 'fx4800bps' - maximum transmission rate in 4800 bps. 'fx7200bps' - maximum transmission rate in 7200 bps. 'fx9600bps' - maximum transmission rate in 9600 bps. 'fx12000bps' - maximum transmission rate in 12000 bps. 'fx14400bps' - maximum transmission rate in 14400 bps. ")


class _T38FaxInfoFieldSize_Type(Integer32):
    """Custom type t38FaxInfoFieldSize based on Integer32"""
    defaultValue = 48

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_T38FaxInfoFieldSize_Type.__name__ = "Integer32"
_T38FaxInfoFieldSize_Object = MibTableColumn
t38FaxInfoFieldSize = _T38FaxInfoFieldSize_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 19, 1, 1, 1, 1, 3),
    _T38FaxInfoFieldSize_Type()
)
t38FaxInfoFieldSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    t38FaxInfoFieldSize.setStatus("deprecated")
if mibBuilder.loadTexts:
    t38FaxInfoFieldSize.setDescription("This object is used to configure the fax information field size in bytes. ")


class _T38HsDataPacketSize_Type(Integer32):
    """Custom type t38HsDataPacketSize based on Integer32"""
    defaultValue = 30

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(10,
              20,
              30,
              40)
        )
    )
    namedValues = NamedValues(
        *(("tenms", 10),
          ("twentyms", 20),
          ("thirtyms", 30),
          ("fortyms", 40))
    )


_T38HsDataPacketSize_Type.__name__ = "Integer32"
_T38HsDataPacketSize_Object = MibTableColumn
t38HsDataPacketSize = _T38HsDataPacketSize_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 19, 1, 1, 1, 1, 4),
    _T38HsDataPacketSize_Type()
)
t38HsDataPacketSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    t38HsDataPacketSize.setStatus("current")
if mibBuilder.loadTexts:
    t38HsDataPacketSize.setDescription("This object specifies the size of primary high speed(HS) - the data packet transmitted after the first phase of a T.38 call. 'tenms' - size of the HS in 10 millisecond. 'twentyms' - size of the HS in 20 millisecond. 'thirtyms' - size of the HS in 30 millisecond. 'fortyms' - size of the HS in 40 millisecond. ")


class _T38LsDataRedundancy_Type(Integer32):
    """Custom type t38LsDataRedundancy based on Integer32"""
    defaultValue = 5

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_T38LsDataRedundancy_Type.__name__ = "Integer32"
_T38LsDataRedundancy_Object = MibTableColumn
t38LsDataRedundancy = _T38LsDataRedundancy_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 19, 1, 1, 1, 1, 5),
    _T38LsDataRedundancy_Type()
)
t38LsDataRedundancy.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    t38LsDataRedundancy.setStatus("current")
if mibBuilder.loadTexts:
    t38LsDataRedundancy.setDescription("This object determines the extent of the internet fax protocol(IFP) packet transmission redundancy for the low-speed control information exchanged during the first phase of a T.38 fax relay connection. Depending on whether forward error correction(FEC) is enabled via the t38ErrorCorrection object, t38LsDataRedundancy has different meaning. If FEC is disabled, then t38LsDataRedundancy is the maximum number of prior IFP packets within an unnumbered datagram protocol transport layer (UDPTL) packet carrying low speed information, not counting the primary or current IFP packet. If FEC is enabled, then t38LsDataRedundancy is the maximum number of FEC messages within a UDPTL packet carrying low speed information. ")


class _T38HsDataRedundancy_Type(Integer32):
    """Custom type t38HsDataRedundancy based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_T38HsDataRedundancy_Type.__name__ = "Integer32"
_T38HsDataRedundancy_Object = MibTableColumn
t38HsDataRedundancy = _T38HsDataRedundancy_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 19, 1, 1, 1, 1, 6),
    _T38HsDataRedundancy_Type()
)
t38HsDataRedundancy.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    t38HsDataRedundancy.setStatus("current")
if mibBuilder.loadTexts:
    t38HsDataRedundancy.setDescription("This object determines the extent of the IFP packet transmission redundancy for the high-speed control and image information exchanged following the initial low-speed phase of a T.38 fax relay connection. Depending on whether FEC is enabled via the t38ErrorCorrection object, t38HsDataRedundancy has different meanings. If FEC is disabled, then t38HsDataRedundancy is the maximum number of prior IFP packets within a UDPTL packet carrying high speed information, not counting the primary or current IFP packet. If FEC is enabled, then t38HsDataRedundancy is the maximum number of FEC messages within a UDPTL packet carrying high speed information. ")


class _T38TCFmethod_Type(Integer32):
    """Custom type t38TCFmethod based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("localTCF", 1),
          ("networkTCF", 2))
    )


_T38TCFmethod_Type.__name__ = "Integer32"
_T38TCFmethod_Object = MibTableColumn
t38TCFmethod = _T38TCFmethod_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 19, 1, 1, 1, 1, 7),
    _T38TCFmethod_Type()
)
t38TCFmethod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    t38TCFmethod.setStatus("current")
if mibBuilder.loadTexts:
    t38TCFmethod.setDescription("This object determines the method used to verify the TCF(Training Check Field). For UDP-based fax transport, its value should be set to networkTCF. For TCP-based fax transport, its value should be set to localTCF. A value of localTCF may be used in rare circumstances for UDP-based fax transport. A value of networkTCF implies that date rate management is done end-to-end between the group 3 fax terminals, in a manner similar to the PSTN(Public Switched Telephone Network). In this case, the TCF training signal is passed transparently by the IP network. A value of localTCF implies that media gateways are actively involved in the training and data rate management procedure, including the generation of the TCF training signal. Data rate management is done by one of the media gateways on the basis of local results and results forwarded over the IP network by the other gateway. The other gateway generates the TCF training signal towards its group 3 fax terminal. ")


class _T38ErrCorrection_Type(Integer32):
    """Custom type t38ErrCorrection based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_T38ErrCorrection_Type.__name__ = "Integer32"
_T38ErrCorrection_Object = MibTableColumn
t38ErrCorrection = _T38ErrCorrection_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 19, 1, 1, 1, 1, 8),
    _T38ErrCorrection_Type()
)
t38ErrCorrection.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    t38ErrCorrection.setStatus("deprecated")
if mibBuilder.loadTexts:
    t38ErrCorrection.setDescription("This object is used to enable/disable the FEC scheme for UDP-based fax transport. ")


class _T38NSFOverride_Type(Integer32):
    """Custom type t38NSFOverride based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_T38NSFOverride_Type.__name__ = "Integer32"
_T38NSFOverride_Object = MibTableColumn
t38NSFOverride = _T38NSFOverride_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 19, 1, 1, 1, 1, 9),
    _T38NSFOverride_Type()
)
t38NSFOverride.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    t38NSFOverride.setStatus("current")
if mibBuilder.loadTexts:
    t38NSFOverride.setDescription("This object is used to enable/disable the gateway to override the NSF(Non-Standard Facilities) code in the following T.30 signals: NSF, NSC (Non-Standard Facilities Command) and NSS (Non-Standard Facilities Set-up). The NSF code is overridden to prevent the group 3 fax machines from synchronizing with each other on the basis of a protocol other the ITU T-series recommendations. If this proprietary synchronization is prevented, the group 3 fax machines will synchronize to the standard T-series protocol. This action is necessary if the fax relay capability of the media gateway is limited to the T-series recommendations. As defined in T.35, the NSF code consists of a one-byte Country Code, a two-byte Terminal Provider Code (also called the Vendor Code), and a variable-length (up to 255 bytes) Terminal Provider-Oriented Code. If t38NSFOverride is enabled, the Country Code and Terminal Provider Code are overridden with the values of the t38NSFCountryCode and t38NSFVendorCode respectively, while the Terminal Provider-Oriented Code (which is a bit-map of manufacturer-specific capabilities) is set to all-zeros. ")


class _T38NSFCountryCode_Type(Integer32):
    """Custom type t38NSFCountryCode based on Integer32"""
    defaultValue = 173

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_T38NSFCountryCode_Type.__name__ = "Integer32"
_T38NSFCountryCode_Object = MibTableColumn
t38NSFCountryCode = _T38NSFCountryCode_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 19, 1, 1, 1, 1, 10),
    _T38NSFCountryCode_Type()
)
t38NSFCountryCode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    t38NSFCountryCode.setStatus("current")
if mibBuilder.loadTexts:
    t38NSFCountryCode.setReference("Per ITU T.35 section 3.1 ")
if mibBuilder.loadTexts:
    t38NSFCountryCode.setDescription("The Country Code in the NSF code is a single-byte field identifying the country where the group 3 fax equipment with non-standard capabilities were manufactured. There are un ratified proposals on the table to extend this to a two-byte field. If the fax relay capability of the gateway is limited to the ITU T-series protocol, the value of the t38NSFCountryCode object is to be written into the Country Code field to preclude non-standard synchronization of the group 3 faxs terminals. Since a value of 0x00 refers to Japan, and a value of 0xFF is a Country Code extension mechanism, these cannot be used to disable non-standard synchronization. The t38NSFCountryCode value used to override NSF-based synchronization is 0xAD (173). If the Country Code is extended to two bytes in the future, the second byte will be set to 0x00. In conjunction with this Country Code, a t38NSFVendorCode value of 0x0051 is used for NSF suppression. It is not possible to use a value of 0x0000 for this suppression since it refers to Compression Labs. To realize NSF suppression, all bytes in the Terminal Provider-Oriented Code field, which describes the manufacturer-specific capabilities, are set to zeros. ")


class _T38NSFVendorCode_Type(Integer32):
    """Custom type t38NSFVendorCode based on Integer32"""
    defaultValue = 81

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_T38NSFVendorCode_Type.__name__ = "Integer32"
_T38NSFVendorCode_Object = MibTableColumn
t38NSFVendorCode = _T38NSFVendorCode_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 19, 1, 1, 1, 1, 11),
    _T38NSFVendorCode_Type()
)
t38NSFVendorCode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    t38NSFVendorCode.setStatus("current")
if mibBuilder.loadTexts:
    t38NSFVendorCode.setReference("Per ITU T.35 section 3.2 ")
if mibBuilder.loadTexts:
    t38NSFVendorCode.setDescription("The Vendor Code (also called the Terminal Provider Code) in the NSF code is a two-byte field identifying the manufacturer of the group 3 fax equipment with non-standard capabilities. If the fax relay capability of the gateway is limited to the ITU T-series protocol, the value of the t38NSFVendorCode object is to be written into the Vendor Code (Terminal Provider Code) field to preclude non-standard synchronization of the group 3 fax terminals. Since a value of 0x0000 refers to Compression Labs, it cannot be used to disable non-standard synchronization. The t38NSFVendorCode value used to override NSF-based synchronization is 0x0051 (81). To realize NSF suppression, this is used in conjunction with the appropriate Country Code referring to the United States, and in conjunction with the setting of all bytes in the Terminal Provider-Oriented Code field, which describes the manufacturer-specific capabilities, to zeros. ")


class _T38NseAckTimeOut_Type(Integer32):
    """Custom type t38NseAckTimeOut based on Integer32"""
    defaultValue = 1000

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(250, 10000),
    )


_T38NseAckTimeOut_Type.__name__ = "Integer32"
_T38NseAckTimeOut_Object = MibTableColumn
t38NseAckTimeOut = _T38NseAckTimeOut_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 19, 1, 1, 1, 1, 12),
    _T38NseAckTimeOut_Type()
)
t38NseAckTimeOut.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    t38NseAckTimeOut.setStatus("current")
if mibBuilder.loadTexts:
    t38NseAckTimeOut.setUnits("milliseconds")
if mibBuilder.loadTexts:
    t38NseAckTimeOut.setDescription("This object defines a timeout value in milliseconds for a provision able timer. This timer is started after sending a NSE(Named Signal Event) 200 while waiting for the NSE 201 acknowledgement or NSE 202 negative acknowledgement. Expiration of the response timer will indicate that the request to switch to T.38 has been rejected or discarded by the far end. The default value is 1 second (1000 ms) and this value can only be set in the increments of 250 ms. ")


class _T38FxLCO_Type(Integer32):
    """Custom type t38FxLCO based on Integer32"""
    defaultValue = 1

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
        *(("gwAndPt", 1),
          ("gw", 2),
          ("ptAndGw", 3),
          ("pt", 4),
          ("off", 5))
    )


_T38FxLCO_Type.__name__ = "Integer32"
_T38FxLCO_Object = MibTableColumn
t38FxLCO = _T38FxLCO_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 19, 1, 1, 1, 1, 13),
    _T38FxLCO_Type()
)
t38FxLCO.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    t38FxLCO.setStatus("current")
if mibBuilder.loadTexts:
    t38FxLCO.setDescription("This object is a configurable default value for the fx(fax option) in LCO(Local Connection Option). In the absence of the MGCP fx LCO, this default value will be used. The MGCP fx LCO will always override this object. The meanings of these enumerated types are: 'gwAndPt': means gateway controlled fax relay is preferred over fax pass through. 'gw': means gateway controlled fax relay (using NSEs). 'ptAndGw': means fax pass through is preferred over gateway controlled fax relay. 'pt': means fax pass through. 'off': means Do not do gateway controlled T.38 fax relay. This does not preclude upspeeding or alteration of silence suppression or echo cancellation settings for the connection. ")


class _T38Redundancy_Type(Integer32):
    """Custom type t38Redundancy based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_T38Redundancy_Type.__name__ = "Integer32"
_T38Redundancy_Object = MibTableColumn
t38Redundancy = _T38Redundancy_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 19, 1, 1, 1, 1, 14),
    _T38Redundancy_Type()
)
t38Redundancy.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    t38Redundancy.setStatus("deprecated")
if mibBuilder.loadTexts:
    t38Redundancy.setDescription("This object is used to enable/disable the Redundancy scheme for UDP-based fax transport. ")


class _T38T30ECM_Type(Integer32):
    """Custom type t38T30ECM based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_T38T30ECM_Type.__name__ = "Integer32"
_T38T30ECM_Object = MibTableColumn
t38T30ECM = _T38T30ECM_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 19, 1, 1, 1, 1, 15),
    _T38T30ECM_Type()
)
t38T30ECM.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    t38T30ECM.setStatus("current")
if mibBuilder.loadTexts:
    t38T30ECM.setDescription("This object is used to enable/disable T.30 Error Correcting Mode(ECM). ECM is a feature implemented by many new fax devices which improves image quality and page compression capabilities through a reliable image data transmission protocol -- ECM. If fax calls are failing due to high packet loss then disabling T.30 ECM may improve the success rate. ")
_T38NotificationPrefix_ObjectIdentity = ObjectIdentity
t38NotificationPrefix = _T38NotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 19, 2)
)
_T38Notifications_ObjectIdentity = ObjectIdentity
t38Notifications = _T38Notifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 19, 2, 0)
)
_T38FaxRelayMIBConformance_ObjectIdentity = ObjectIdentity
t38FaxRelayMIBConformance = _T38FaxRelayMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 19, 3)
)
_T38FaxRelayMIBCompliances_ObjectIdentity = ObjectIdentity
t38FaxRelayMIBCompliances = _T38FaxRelayMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 19, 3, 1)
)
_T38FaxRelayMIBGroups_ObjectIdentity = ObjectIdentity
t38FaxRelayMIBGroups = _T38FaxRelayMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 19, 3, 2)
)

# Managed Objects groups

t38FaxRelayGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 19, 3, 2, 1)
)
t38FaxRelayGroup.setObjects(
      *(("CISCO-WAN-T38-FAXRELAY-MIB", "t38MaxFaxTxRate"),
        ("CISCO-WAN-T38-FAXRELAY-MIB", "t38FaxInfoFieldSize"),
        ("CISCO-WAN-T38-FAXRELAY-MIB", "t38HsDataPacketSize"),
        ("CISCO-WAN-T38-FAXRELAY-MIB", "t38LsDataRedundancy"),
        ("CISCO-WAN-T38-FAXRELAY-MIB", "t38HsDataRedundancy"),
        ("CISCO-WAN-T38-FAXRELAY-MIB", "t38TCFmethod"),
        ("CISCO-WAN-T38-FAXRELAY-MIB", "t38ErrCorrection"),
        ("CISCO-WAN-T38-FAXRELAY-MIB", "t38NSFOverride"),
        ("CISCO-WAN-T38-FAXRELAY-MIB", "t38NSFCountryCode"),
        ("CISCO-WAN-T38-FAXRELAY-MIB", "t38NSFVendorCode"),
        ("CISCO-WAN-T38-FAXRELAY-MIB", "t38NseAckTimeOut"),
        ("CISCO-WAN-T38-FAXRELAY-MIB", "t38FxLCO"),
        ("CISCO-WAN-T38-FAXRELAY-MIB", "t38Redundancy"),
        ("CISCO-WAN-T38-FAXRELAY-MIB", "t38T30ECM"))
)
if mibBuilder.loadTexts:
    t38FaxRelayGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    t38FaxRelayGroup.setDescription("This group contains objects related to configuration of T38 fax relay. ")

t38FaxRelayGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 19, 3, 2, 2)
)
t38FaxRelayGroupRev1.setObjects(
      *(("CISCO-WAN-T38-FAXRELAY-MIB", "t38MaxFaxTxRate"),
        ("CISCO-WAN-T38-FAXRELAY-MIB", "t38HsDataPacketSize"),
        ("CISCO-WAN-T38-FAXRELAY-MIB", "t38LsDataRedundancy"),
        ("CISCO-WAN-T38-FAXRELAY-MIB", "t38HsDataRedundancy"),
        ("CISCO-WAN-T38-FAXRELAY-MIB", "t38TCFmethod"),
        ("CISCO-WAN-T38-FAXRELAY-MIB", "t38NSFOverride"),
        ("CISCO-WAN-T38-FAXRELAY-MIB", "t38NSFCountryCode"),
        ("CISCO-WAN-T38-FAXRELAY-MIB", "t38NSFVendorCode"),
        ("CISCO-WAN-T38-FAXRELAY-MIB", "t38NseAckTimeOut"),
        ("CISCO-WAN-T38-FAXRELAY-MIB", "t38FxLCO"),
        ("CISCO-WAN-T38-FAXRELAY-MIB", "t38T30ECM"))
)
if mibBuilder.loadTexts:
    t38FaxRelayGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    t38FaxRelayGroupRev1.setDescription("The collection of objects that were supported earlier but deprecated now. ")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

t38FaxRelayMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 19, 3, 1, 1)
)
t38FaxRelayMIBCompliance.setObjects(
    ("CISCO-WAN-T38-FAXRELAY-MIB", "t38FaxRelayGroup")
)
if mibBuilder.loadTexts:
    t38FaxRelayMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    t38FaxRelayMIBCompliance.setDescription("The compliance statement for t38 fax relay group which implement t38FaxRelayGrp MIB. ")

t38FaxRelayMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 19, 3, 1, 2)
)
t38FaxRelayMIBComplianceRev1.setObjects(
    ("CISCO-WAN-T38-FAXRELAY-MIB", "t38FaxRelayGroupRev1")
)
if mibBuilder.loadTexts:
    t38FaxRelayMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    t38FaxRelayMIBComplianceRev1.setDescription("The compliance statement for t38 fax relay group which implement t38FaxRelayGrp MIB. ")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WAN-T38-FAXRELAY-MIB",
    **{"ciscoWanT38FaxRelayMIB": ciscoWanT38FaxRelayMIB,
       "ciscoWanT38FaxRelayMIBObjects": ciscoWanT38FaxRelayMIBObjects,
       "t38FaxRelayGrp": t38FaxRelayGrp,
       "t38FaxRelayGrpTable": t38FaxRelayGrpTable,
       "t38FaxRelayGrpEntry": t38FaxRelayGrpEntry,
       "t38vismDs1Number": t38vismDs1Number,
       "t38MaxFaxTxRate": t38MaxFaxTxRate,
       "t38FaxInfoFieldSize": t38FaxInfoFieldSize,
       "t38HsDataPacketSize": t38HsDataPacketSize,
       "t38LsDataRedundancy": t38LsDataRedundancy,
       "t38HsDataRedundancy": t38HsDataRedundancy,
       "t38TCFmethod": t38TCFmethod,
       "t38ErrCorrection": t38ErrCorrection,
       "t38NSFOverride": t38NSFOverride,
       "t38NSFCountryCode": t38NSFCountryCode,
       "t38NSFVendorCode": t38NSFVendorCode,
       "t38NseAckTimeOut": t38NseAckTimeOut,
       "t38FxLCO": t38FxLCO,
       "t38Redundancy": t38Redundancy,
       "t38T30ECM": t38T30ECM,
       "t38NotificationPrefix": t38NotificationPrefix,
       "t38Notifications": t38Notifications,
       "t38FaxRelayMIBConformance": t38FaxRelayMIBConformance,
       "t38FaxRelayMIBCompliances": t38FaxRelayMIBCompliances,
       "t38FaxRelayMIBCompliance": t38FaxRelayMIBCompliance,
       "t38FaxRelayMIBComplianceRev1": t38FaxRelayMIBComplianceRev1,
       "t38FaxRelayMIBGroups": t38FaxRelayMIBGroups,
       "t38FaxRelayGroup": t38FaxRelayGroup,
       "t38FaxRelayGroupRev1": t38FaxRelayGroupRev1}
)
